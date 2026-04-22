<<<<<<< HEAD
import os
import re
import smtplib
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr
=======
import json
import os
import smtplib
from datetime import datetime
from email.mime.text import MIMEText
from email.header import Header
from pathlib import Path
from typing import Any, Dict
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153

import requests


<<<<<<< HEAD
CITY_CODE_MAP: dict[str, str] = {}
FALLBACK_CITY_CODE_MAP = {
=======
CITY_CODE_MAP: Dict[str, str] = {
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153
    "北京": "101010100",
    "上海": "101020100",
    "广州": "101280101",
    "深圳": "101280601",
    "杭州": "101210101",
<<<<<<< HEAD
    "重庆": "101040100",
    "成都": "101270101",
    "武汉": "101200101",
}


def load_city_codes() -> None:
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


def get_weather_json(city_name: str) -> dict:
    if not CITY_CODE_MAP:
        load_city_codes()

    city_name = (city_name or "").strip()
    if city_name not in CITY_CODE_MAP:
        return {"code": 404, "msg": f"未找到城市：{city_name}", "data": None}

    try:
        response = requests.get(
            f"http://t.weather.sojson.com/api/weather/city/{CITY_CODE_MAP[city_name]}",
            timeout=5,
        )
        response.raise_for_status()
        data = response.json()
        return {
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
    except Exception as error:
        return {"code": 500, "msg": f"天气查询失败：{error}", "data": None}


def get_current_time() -> dict:
    now = datetime.now()
    weekdays = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]
    return {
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


def get_stock_price_cn(ticker: str) -> dict:
    ticker = str(ticker or "").strip()
    if not ticker:
        return {"code": 400, "msg": "股票代码不能为空", "data": None}

=======
    "南京": "101190101",
    "武汉": "101200101",
    "成都": "101270101",
    "重庆": "101040100",
    "西安": "101110101",
    "天津": "101030100",
    "苏州": "101190401",
    "郑州": "101180101",
    "长沙": "101250101",
    "沈阳": "101070101",
    "青岛": "101120101",
    "大连": "101070201",
    "厦门": "101230201",
    "宁波": "101210401",
    "昆明": "101290101",
}


def get_current_time():
    """获取当前时间并返回代码所在文件信息"""
    current_file = str(Path(__file__).resolve())
    return {
        "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source_file": current_file
    }


def get_current_date():
    """获取今天的日期"""
    today = datetime.now()
    return {
        "date": today.strftime("%Y年%m月%d日"),
        "year": today.year,
        "month": today.month,
        "day": today.day
    }


def get_weekday():
    """获取今天是星期几"""
    weekdays = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]
    today = datetime.now()
    return {
        "weekday": weekdays[today.weekday()],
        "weekday_index": today.weekday()
    }


def get_stock_price_cn(ticker: str) -> Dict[str, Any]:
    """获取A股股票实时行情（新浪财经接口）

    Args:
        ticker: 6位股票代码，如"600519"（沪市）、"000001"（深市）

    Returns:
        包含股票价格信息的字典
    """
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153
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
<<<<<<< HEAD
            return {"code": 404, "msg": f"未找到股票：{ticker}", "data": None}
=======
            return {"status": "error", "message": f"未找到股票：{ticker}"}
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153

        result = {
            "name": data[0],
            "ticker": ticker,
            "current_price": float(data[3]),
            "open": float(data[1]),
            "last_close": float(data[2]),
            "high": float(data[4]),
            "low": float(data[5]),
            "change_percent": round((float(data[3]) - float(data[2])) / float(data[2]) * 100, 2),
<<<<<<< HEAD
        }
        return {"code": 200, "msg": "查询成功", "data": result}
    except Exception as error:
        return {"code": 500, "msg": f"股价查询失败：{error}", "data": None}


def is_valid_email(email: str) -> bool:
    return re.match(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", email or "") is not None


def send_email(to_email: str, subject: str, body: str) -> dict:
    if not is_valid_email(to_email):
        return {"code": 400, "msg": f"邮箱格式不合法：{to_email}", "data": None}
    if not subject or not body:
        return {"code": 400, "msg": "邮件主题和正文不能为空", "data": None}

=======
            "status": "success"
        }
        return result

    except Exception as e:
        return {"status": "error", "message": f"获取失败：{str(e)}"}


def send_email(to_email: str, subject: str, body: str) -> Dict[str, Any]:
    """发送邮件（使用SMTP协议）

    Args:
        to_email: 收件人邮箱地址
        subject: 邮件主题
        body: 邮件正文内容

    Returns:
        包含发送结果的字典
    """
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153
    smtp_server = os.environ.get("SMTP_SERVER", "smtp.qq.com")
    smtp_port = int(os.environ.get("SMTP_PORT", "587"))
    smtp_username = os.environ.get("SMTP_USERNAME", "")
    smtp_password = os.environ.get("SMTP_PASSWORD", "")
<<<<<<< HEAD
    from_email = os.environ.get("FROM_EMAIL", "")
    from_name = os.environ.get("FROM_NAME", "AI Agent")

    if not smtp_username or not smtp_password or not from_email:
        return {"code": 500, "msg": "邮件服务配置不完整", "data": None}

    try:
        message = MIMEMultipart()
        message["From"] = formataddr((from_name, from_email))
        message["To"] = to_email
        message["Subject"] = subject
        message.attach(MIMEText(body, "plain", "utf-8"))

        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()
        server.login(smtp_username, smtp_password)
        server.sendmail(from_email, [to_email], message.as_string())
        server.quit()

        return {
            "code": 200,
            "msg": "邮件发送成功",
            "data": {
                "to_email": to_email,
                "subject": subject,
                "sent_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            },
        }
    except Exception as error:
        return {"code": 500, "msg": f"邮件发送失败：{error}", "data": None}


def send_dingtalk_message(
    webhook_url: str, content: str, at_mobiles: list[str] | None = None, is_at_all: bool = False
) -> dict:
    if not webhook_url or not content:
        return {"code": 400, "msg": "Webhook 和消息内容不能为空", "data": None}

    try:
        response = requests.post(
            webhook_url,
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
            return {
                "code": 200,
                "msg": "钉钉消息发送成功",
                "data": {"sent_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")},
            }

        return {
            "code": 500,
            "msg": f"钉钉消息发送失败：{result.get('errmsg', '未知错误')}",
            "data": result,
        }
    except Exception as error:
        return {"code": 500, "msg": f"钉钉消息发送失败：{error}", "data": None}
=======
    from_email = os.environ.get("FROM_EMAIL", smtp_username)
    from_name = os.environ.get("FROM_NAME", "AI数字人助手")

    if not smtp_username or not smtp_password:
        return {"status": "error", "message": "SMTP配置未设置，请在.env文件中配置SMTP_USERNAME和SMTP_PASSWORD"}

    send_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        msg = MIMEText(body, "plain", "utf-8")
        msg["Subject"] = str(Header(subject, "utf-8"))
        msg["From"] = f"{from_email}"
        msg["To"] = to_email

        with smtplib.SMTP_SSL(smtp_server, 465) as server:
            server.login(smtp_username, smtp_password)
            server.sendmail(from_email, [to_email], msg.as_string())

        return {
            "status": "success",
            "success": True,
            "message": "邮件发送成功",
            "to": to_email,
            "subject": subject,
            "send_time": send_time,
            "from_name": from_name,
            "from_email": from_email
        }

    except Exception as e:
        return {"status": "error", "success": False, "message": f"邮件发送失败：{str(e)}"}


def get_weather(city: str) -> Dict[str, Any]:
    """获取指定城市的天气信息
    
    Args:
        city: 城市名称，如"北京"、"广州"、"深圳"等
        
    Returns:
        包含天气信息的字典
    """
    city_code = CITY_CODE_MAP.get(city)
    if not city_code:
        available_cities = "、".join(CITY_CODE_MAP.keys())
        return {
            "error": "不支持的城市",
            "message": f"暂不支持查询 {city} 的天气，支持的城市有：{available_cities}"
        }
    
    try:
        url = f"http://t.weather.sojson.com/api/weather/city/{city_code}"
        response = requests.get(url, timeout=10)
        if not response.ok:
            return {"error": "请求失败", "message": f"天气接口返回错误：{response.status_code}"}
        
        data = response.json()
        if data.get("status") != 200:
            return {"error": "接口错误", "message": data.get("message", "未知错误")}
        
        weather_info = data.get("data", {}).get("weather", {})
        forecast = data.get("data", {}).get("forecast", [{}])[0] if data.get("data", {}).get("forecast") else {}
        
        result = {
            "city": city,
            "date": weather_info.get("date", ""),
            "week": forecast.get("week", ""),
            "weather": weather_info.get("type", ""),
            "temperature": weather_info.get("tem", ""),
            "temperature_range": f"{forecast.get('low', '').replace('低温 ', '')} ~ {forecast.get('high', '').replace('高温 ', '')}",
            "wind": f"{forecast.get('fx', '')} {forecast.get('fl', '')}",
            "aqi": forecast.get("aqi", ""),
            "aqi_level": forecast.get("aqiInfo", {}).get("level", "") if isinstance(forecast.get("aqiInfo"), dict) else "",
            "notice": forecast.get("notice", ""),
            "pm25": data.get("data", {}).get("pm25", ""),
            "pm10": data.get("data", {}).get("pm10", ""),
        }
        return result
        
    except requests.RequestException as e:
        return {"error": "网络错误", "message": f"无法连接到天气服务：{str(e)}"}
    except (KeyError, ValueError, json.JSONDecodeError) as e:
        return {"error": "数据解析错误", "message": f"无法解析天气数据：{str(e)}"}


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "获取当前时间，包括小时、分钟、秒。适用于回答'现在几点了'、'现在时间'、'几点'等问题。",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_current_date",
            "description": "获取今天的日期。适用于回答'今天是几号'、'今天是多久'、'日期'等问题。",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_weekday",
            "description": "获取今天是星期几。适用于回答'今天星期几'、'今天周几'、'礼拜几'等问题。",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
{
        "type": "function",
        "function": {
            "name": "get_stock_price_cn",
            "description": "获取A股股票实时行情，通过新浪财经接口查询。适用于回答'股票XX价格'、'XX股现在多少钱'、'查询股票行情'等问题。股票代码为6位数字，如600519（贵州茅台）、000001（平安银行）、300750（宁德时代）等。",
            "parameters": {
                "type": "object",
                "properties": {
                    "ticker": {
                        "type": "string",
                        "description": "股票代码，6位数字，如'600519'、'000001'、'300750'"
                    }
                },
                "required": ["ticker"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "获取指定城市的天气情况，包括温度、天气状况、风力、空气质量等信息。适用于回答'XX今天天气如何'、'XX今天多少度'、'XX下雨吗'等问题。如果没有指定城市，默认查询广州。",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "城市名称，如'北京'、'上海'、'广州'、'深圳'、'杭州'、'南京'、'武汉'、'成都'、'重庆'、'西安'等"
                    }
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "send_email",
            "description": "发送电子邮件。适用于回答'发送邮件'、'发邮件给XX'、'发送邮件'等问题。需要提供收件人邮箱地址、邮件主题和邮件内容。",
            "parameters": {
                "type": "object",
                "properties": {
                    "to_email": {
                        "type": "string",
                        "description": "收件人邮箱地址，如'test@example.com'"
                    },
                    "subject": {
                        "type": "string",
                        "description": "邮件主题"
                    },
                    "body": {
                        "type": "string",
                        "description": "邮件正文内容"
                    }
                },
                "required": ["to_email", "subject", "body"]
            }
        }
    }
]
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153
