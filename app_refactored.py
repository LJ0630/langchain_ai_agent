"""
AI Agent 重构版本
使用 LangChain 组件实现：
1. ChatOllama 替换 requests.post
2. @tool 装饰器定义工具
3. LCEL Chain
4. Memory 会话记忆
5. JsonOutputParser
"""

import os
import re
import smtplib
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr

import requests
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.tools import tool

load_dotenv()

OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "127.0.0.1:11434")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "qwen3:8b")
DINGTALK_WEBHOOK = os.environ.get("DINGTALK_WEBHOOK", "")
SMTP_SERVER = os.environ.get("SMTP_SERVER", "smtp.qq.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))
SMTP_USERNAME = os.environ.get("SMTP_USERNAME", "")
SMTP_PASSWORD = os.environ.get("SMTP_PASSWORD", "")
FROM_EMAIL = os.environ.get("FROM_EMAIL", "")
FROM_NAME = os.environ.get("FROM_NAME", "AI Agent")

CITY_CODE_MAP: dict[str, str] = {}
FALLBACK_CITY_CODE_MAP = {
    "北京": "101010100",
    "上海": "101020100",
    "广州": "101280101",
    "深圳": "101280601",
    "杭州": "101210101",
    "重庆": "101040100",
    "成都": "101270101",
    "武汉": "101200101",
}


def load_city_codes() -> None:
    """加载城市代码映射"""
    global CITY_CODE_MAP
    try:
        response = requests.get("http://cdn.sojson.com/_city.json", timeout=5)
        response.raise_for_status()
        for city in response.json():
            city_name = city.get("city_name")
            city_code = city.get("city_code")
            if city_name and city_code:
                CITY_CODE_MAP[city_name] = city_code
    except Exception:
        CITY_CODE_MAP.update(FALLBACK_CITY_CODE_MAP)


@tool
def get_time() -> str:
    """
    获取当前系统时间。

    Returns:
        包含当前日期、时间的JSON字符串，包括：
        - current_time: 当前时间 (HH:MM:SS)
        - current_date: 当前日期 (YYYY-MM-DD)
        - weekday: 星期几（英文）
        - weekday_cn: 星期几（中文）
        - full_datetime: 完整日期时间
    """
    now = datetime.now()
    weekdays = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]
    result = {
        "code": 200,
        "msg": "查询成功",
        "data": {
            "current_time": now.strftime("%H:%M:%S"),
            "current_date": now.strftime("%Y-%m-%d"),
            "weekday": now.strftime("%A"),
            "weekday_cn": weekdays[now.weekday()],
            "full_datetime": now.strftime("%Y-%m-%d %H:%M:%S"),
        },
    }
    return str(result)


@tool
def get_weather(city_name: str) -> str:
    """
    查询指定城市的天气信息。

    Args:
        city_name: 城市名称，例如"北京"、"上海"、"广州"

    Returns:
        包含天气信息的JSON字符串，包括：
        - city: 城市名称
        - temperature: 当前温度
        - humidity: 湿度
        - today_weather: 今日天气类型
        - low_temperature: 最低温度
        - high_temperature: 最高温度
    """
    global CITY_CODE_MAP
    if not CITY_CODE_MAP:
        load_city_codes()

    city_name = (city_name or "").strip()
    if city_name not in CITY_CODE_MAP:
        return str({"code": 404, "msg": f"未找到城市：{city_name}", "data": None})

    try:
        response = requests.get(
            f"http://t.weather.sojson.com/api/weather/city/{CITY_CODE_MAP[city_name]}",
            timeout=5,
        )
        response.raise_for_status()
        data = response.json()
        result = {
            "code": 200,
            "msg": "查询成功",
            "data": {
                "city": data["cityInfo"]["city"],
                "temperature": data["data"]["wendu"],
                "humidity": data["data"]["shidu"],
                "today_weather": data["data"]["forecast"][0]["type"],
                "low_temperature": data["data"]["forecast"][0]["low"],
                "high_temperature": data["data"]["forecast"][0]["high"],
            },
        }
        return str(result)
    except Exception as error:
        return str({"code": 500, "msg": f"天气查询失败：{error}", "data": None})


@tool
def get_stock_price(ticker: str) -> str:
    """
    查询中国A股股票的实时价格。

    Args:
        ticker: 股票代码，例如"600519"（茅台）、"000001"（平安银行）

    Returns:
        包含股票价格信息的JSON字符串，包括：
        - name: 股票名称
        - ticker: 股票代码
        - current_price: 当前价格
        - open: 开盘价
        - last_close: 昨收价
        - high: 最高价
        - low: 最低价
        - change_percent: 涨跌幅百分比
    """
    ticker = str(ticker or "").strip()
    if not ticker:
        return str({"code": 400, "msg": "股票代码不能为空", "data": None})

    try:
        if ticker.startswith("6"):
            code = f"sh{ticker}"
        else:
            code = f"sz{ticker}"

        url = f"https://hq.sinajs.cn/list={code}"
        headers = {"Referer": "https://finance.sina.com/"}
        res = requests.get(url, headers=headers, timeout=5)
        res.raise_for_status()

        data = res.text.split('"')[1].split(',')

        if len(data) < 3:
            return str({"code": 404, "msg": f"未找到股票：{ticker}", "data": None})

        result = {
            "code": 200,
            "msg": "查询成功",
            "data": {
                "name": data[0],
                "ticker": ticker,
                "current_price": float(data[3]),
                "open": float(data[1]),
                "last_close": float(data[2]),
                "high": float(data[4]),
                "low": float(data[5]),
                "change_percent": round((float(data[3]) - float(data[2])) / float(data[2]) * 100, 2),
            },
        }
        return str(result)
    except Exception as error:
        return str({"code": 500, "msg": f"股价查询失败：{error}", "data": None})


@tool
def send_email_tool(to_email: str, subject: str, body: str) -> str:
    """
    发送电子邮件。

    Args:
        to_email: 收件人邮箱地址
        subject: 邮件主题
        body: 邮件正文内容

    Returns:
        包含发送结果的JSON字符串，包括：
        - to_email: 收件人邮箱
        - subject: 邮件主题
        - sent_time: 发送时间
    """
    if not re.match(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", to_email or ""):
        return str({"code": 400, "msg": f"邮箱格式不合法：{to_email}", "data": None})
    if not subject or not body:
        return str({"code": 400, "msg": "邮件主题和正文不能为空", "data": None})

    if not SMTP_USERNAME or not SMTP_PASSWORD or not FROM_EMAIL:
        return str({"code": 500, "msg": "邮件服务配置不完整", "data": None})

    try:
        message = MIMEMultipart()
        message["From"] = formataddr((FROM_NAME, FROM_EMAIL))
        message["To"] = to_email
        message["Subject"] = subject
        message.attach(MIMEText(body, "plain", "utf-8"))

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SMTP_USERNAME, SMTP_PASSWORD)
        server.sendmail(FROM_EMAIL, [to_email], message.as_string())
        server.quit()

        result = {
            "code": 200,
            "msg": "邮件发送成功",
            "data": {
                "to_email": to_email,
                "subject": subject,
                "sent_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            },
        }
        return str(result)
    except Exception as error:
        return str({"code": 500, "msg": f"邮件发送失败：{error}", "data": None})


@tool
def send_dingtalk(content: str, at_mobiles: list[str] | None = None, is_at_all: bool = False) -> str:
    """
    向钉钉群机器人发送文本消息。

    Args:
        content: 要发送的消息内容
        at_mobiles: @指定人员的手机号列表（可选）
        is_at_all: 是否@所有人（可选，默认False）

    Returns:
        包含发送结果的JSON字符串，包括：
        - sent_time: 发送时间
    """
    if not DINGTALK_WEBHOOK or not content:
        return str({"code": 400, "msg": "Webhook 和消息内容不能为空", "data": None})

    try:
        response = requests.post(
            DINGTALK_WEBHOOK,
            json={
                "msgtype": "text",
                "text": {"content": content},
                "at": {"atMobiles": at_mobiles or [], "isAtAll": is_at_all},
            },
            timeout=10,
        )
        response.raise_for_status()
        result = response.json()

        if result.get("errcode") == 0:
            return str({
                "code": 200,
                "msg": "钉钉消息发送成功",
                "data": {"sent_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")},
            })

        return str({
            "code": 500,
            "msg": f"钉钉消息发送失败：{result.get('errmsg', '未知错误')}",
            "data": result,
        })
    except Exception as error:
        return str({"code": 500, "msg": f"钉钉消息发送失败：{error}", "data": None})


TOOLS = [get_time, get_weather, get_stock_price, send_email_tool, send_dingtalk]

SYSTEM_PROMPT = """你是一个自然、亲切、聪明的中文数字人助手。
你具备以下工具能力：
- get_time: 获取当前时间
- get_weather: 查询天气，需要传入城市名称
- get_stock_price: 查询股票价格，需要传入股票代码
- send_email_tool: 发送邮件，需要传入邮箱、主题、正文
- send_dingtalk: 发送钉钉消息，需要传入消息内容

请根据用户需求正确调用相应工具。
回答自然、简洁，口语化。
"""

llm = ChatOllama(
    model=OLLAMA_MODEL,
    temperature=0.2,
    host=OLLAMA_HOST
)

llm_with_tools = llm.bind_tools(TOOLS)

parser = JsonOutputParser()

def create_chain():
    """
    创建 LCEL Chain
    """
    from langchain_core.runnables import RunnablePassthrough
    
    chain = (
        RunnablePassthrough.assign(
            messages=lambda x: x.get("messages", [])
        )
        | llm_with_tools
    )
    return chain


def create_chain_with_history():
    """
    创建带 Memory 的 LCEL Chain
    """
    chain = create_chain()
    
    chain_with_history = RunnableWithMessageHistory(
        chain,
        lambda session_id: {"messages": []},
        input_messages_key="messages",
        history_messages_key="history",
    )
    
    return chain_with_history


if __name__ == "__main__":
    chain = create_chain_with_history()
    
    session_id = "default"
    
    print("AI Agent 已启动（输入 exit 退出）\n")
    
    while True:
        user_input = input("你：")
        
        if user_input.lower() == "exit":
            break
        
        messages = [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=user_input)
        ]
        
        try:
            response = chain.invoke(
                {"messages": messages},
                config={"configurable": {"session_id": session_id}}
            )
            
            if hasattr(response, "tool_calls") and response.tool_calls:
                for tool_call in response.tool_calls:
                    tool_name = tool_call["name"]
                    tool_args = tool_call.get("args", {})
                    
                    print(f"[调用工具: {tool_name}]")
                    
                    if tool_name == "get_time":
                        result = get_time.invoke({})
                    elif tool_name == "get_weather":
                        result = get_weather.invoke(tool_args)
                    elif tool_name == "get_stock_price":
                        result = get_stock_price.invoke(tool_args)
                    elif tool_name == "send_email_tool":
                        result = send_email_tool.invoke(tool_args)
                    elif tool_name == "send_dingtalk":
                        result = send_dingtalk.invoke(tool_args)
                    else:
                        result = "未知工具"
                    
                    print(f"[工具返回: {result}]")
                    
                    messages.append(response)
                    messages.append(HumanMessage(content=f"工具返回结果：{result}"))
                    
                    final_response = llm.invoke(messages)
                    print("AI：", final_response.content)
            else:
                print("AI：", response.content)
                
        except Exception as e:
            print(f"错误: {e}")
