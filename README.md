<<<<<<< HEAD
# AI Agent 数字人

基于 Ollama 本地大语言模型和 Edge-TTS 语音合成的数字人对话系统。

## 功能特性

- **本地大模型对话**：集成 Ollama，支持 Qwen3、DeepSeek-R1 等本地模型
- **语音合成播报**：使用 Microsoft Edge-TTS 进行语音输出
- **语音识别输入**：支持浏览器 Web Speech API 语音输入
- **智能工具调用**：
  - 获取当前时间
  - 查询天气（支持国内主要城市）
  - 查询 A 股股票价格
  - 发送电子邮件
  - 发送钉钉消息
- **多语言支持**：支持普通话、粤语、英语、日语、韩语等 14 种语言

## 技术栈

- **后端**：Python Flask
- **前端**：原生 HTML/CSS/JavaScript
- **AI 模型**：Ollama (Qwen3/DeepSeek-R1)
- **语音合成**：Microsoft Edge-TTS
- **股票数据**：efinance
- **LLM框架**：LangChain
=======
# AI Agent 智能聊天数字人

基于 Ollama 和 Edge-TTS 的本地 AI 数字人助手，支持语音对话、时间查询、天气查询、股票查询、邮件发送等功能。

## 功能特性

- 💬 **智能对话**: 基于 Ollama 本地大模型的自然语言对话
- 🗣️ **语音合成**: 使用 Edge-TTS 实现高质量语音输出
- ⏰ **时间查询**: 支持查询当前时间、日期、星期几
- 🌤️ **天气查询**: 支持查询全国主要城市天气情况
- 📈 **股票查询**: 支持查询 A 股实时行情
- 📧 **邮件发送**: 支持发送电子邮件
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153

## 环境要求

- Python 3.8+
<<<<<<< HEAD
- Ollama 服务（本地运行）
- 支持 Web Speech API 的现代浏览器
=======
- Ollama 服务运行中 (默认: http://127.0.0.1:11434)
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

<<<<<<< HEAD
### 2. 配置环境变量

创建 `.env` 文件，配置以下内容：

```bash
# 邮件服务配置（如需发送邮件功能）
SMTP_SERVER=smtp.qq.com
SMTP_PORT=587
SMTP_USERNAME=your_email@qq.com
SMTP_PASSWORD=your_authorization_code
FROM_EMAIL=your_email@qq.com
FROM_NAME=AI Agent

# Ollama 服务地址
OLLAMA_URL=http://127.0.0.1:11434/api/chat

# Edge-TTS 语音参数
EDGE_TTS_RATE=+0%
EDGE_TTS_VOLUME=+0%
EDGE_TTS_PITCH=+0Hz

# 服务器配置
HOST=127.0.0.1
PORT=3000
```

### 3. 启动 Ollama

确保 Ollama 服务正在运行：

```bash
# 启动 Ollama 服务
ollama serve

# 下载模型（根据需要选择）
ollama pull qwen3:8b
ollama pull deepseek-r1:7b
```

### 4. 启动应用
=======
### 2. 启动服务
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153

```bash
python app.py
```

<<<<<<< HEAD
### 5. 访问界面

打开浏览器访问：`http://127.0.0.1:3000`

## 使用说明

### 对话交互

1. 在文本框中输入想说的话
2. 点击"发送"按钮或按 Enter 键提交
3. 数字人会自动回答并进行语音播报

### 工具调用示例

- **查询时间**："现在几点了？"
- **查询天气**："北京天气怎么样？"
- **查询股票**："茅台股票现在多少钱？"
- **发送邮件**："帮我发一封邮件，主题是测试，内容是你好"
- **发送钉钉**："在钉钉群里发一条消息，说大家好"

### 设置选项

- **模型选择**：支持切换 Qwen3:0.6b、Qwen3:8b、DeepSeek-R1:7b
- **语言选择**：支持 14 种语言的对话和语音输出
- **语音开关**：可随时开启/关闭语音播报
- **语音输入**：点击"语音输入"按钮进行语音输入
=======
服务将在 http://127.0.0.1:3000 启动

### 3. 配置说明

支持的环境变量：

| 变量名 | 默认值 | 说明 |
|--------|--------|------|
| OLLAMA_URL | http://127.0.0.1:11434/api/chat | Ollama API 地址 |
| HOST | 127.0.0.1 | 服务绑定地址 |
| PORT | 3000 | 服务端口 |
| EDGE_VOICE_ZH_CN | zh-CN-XiaoxiaoNeural | 中文语音 |
| EDGE_VOICE_EN_US | en-US-JennyNeural | 英文语音 |

## 可用工具

### 时间查询工具

- `get_current_time` - 获取当前时间
- `get_current_date` - 获取今天日期
- `get_weekday` - 获取今天是星期几

### 天气查询工具

- `get_weather` - 获取城市天气信息

支持城市：北京、上海、广州、深圳、杭州、南京、武汉、成都、重庆、西安、天津、苏州、郑州、长沙、沈阳、青岛、大连、厦门、宁波、昆明

### 股票查询工具

- `get_stock_price_cn` - 获取 A 股股票实时行情

支持股票代码：6位数代码，如 600519（贵州茅台）、000001（平安银行）、300750（宁德时代）

### 邮件发送工具

- `send_email` - 发送电子邮件

需要提供收件人邮箱、邮件主题和邮件正文

## API 接口

### 聊天接口

```
POST /api/chat
```

请求参数：
```json
{
  "model": "qwen3:8b",
  "language": "zh-CN",
  "messages": [
    {"role": "user", "content": "你好"}
  ]
}
```

### 语音合成接口

```
POST /api/tts
```

请求参数：
```json
{
  "text": "你好",
  "language": "zh-CN"
}
```

### TTS 状态查询

```
GET /api/tts-status?language=zh-CN
```
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153

## 项目结构

```
ai-agent/
<<<<<<< HEAD
├── app.py              # Flask 后端主程序（原始版本）
├── app_refactored.py   # LangChain 重构版本
├── tools.py            # 工具函数（天气、股票、邮件、钉钉）
├── test_stock.py       # 股票查询测试脚本
├── requirements.txt    # Python 依赖
├── .env                # 环境变量配置
├── .gitignore          # Git 忽略文件
├── public/
│   ├── index.html      # 前端页面
│   ├── app.js          # 前端逻辑
│   └── styles.css      # 样式文件
└── resources/
    └── avatar.jpg      # 数字人头像
```

## API 接口

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/chat` | POST | 对话接口 |
| `/api/tts` | POST | 语音合成接口 |
| `/api/tts-status` | GET | TTS 状态查询 |

## LangChain 重构版本

项目提供了基于 LangChain 框架的重构版本 `app_refactored.py`，主要特性：

### 重构内容

1. **@tool 装饰器**：使用 LangChain 的 `@tool` 装饰器定义工具函数
   - `get_time()` - 获取当前时间
   - `get_weather(city_name)` - 查询天气
   - `get_stock_price(ticker)` - 查询股票价格
   - `send_email_tool(to_email, subject, body)` - 发送邮件
   - `send_dingtalk(content, at_mobiles, is_at_all)` - 发送钉钉消息

2. **ChatOllama**：替换原始的 `requests.post` 调用为 `langchain_ollama.ChatOllama`

3. **LCEL Chain**：使用 LangChain Expression Language 构建调用链

4. **Memory**：使用 `RunnableWithMessageHistory` 实现会话记忆功能

5. **JsonOutputParser**：使用 `JsonOutputParser` 解析模型输出

### 启动 LangChain 版本

```bash
python app_refactored.py
```

### LangChain 版本配置

在 `.env` 文件中添加：

```bash
# LangChain 版本配置
OLLAMA_HOST=127.0.0.1:11434
OLLAMA_MODEL=qwen3:8b
```

## 注意事项

1. 首次使用需确保 Ollama 服务正常运行
2. 邮件发送功能需要配置 SMTP 授权码
3. 股票查询依赖 `efinance` 库，需确保网络通畅
4. 语音输入需要浏览器支持 Web Speech API
=======
├── app.py              # Flask 后端主程序
├── tools.py            # 工具函数定义
├── requirements.txt    # Python 依赖
├── public/             # 前端静态文件
│   ├── index.html
│   ├── app.js
│   └── styles.css
└── resources/          # 静态资源
    └── avatar.jpg
```

## 技术栈

- **后端**: Flask + Python
- **AI 模型**: Ollama (Qwen3 等)
- **语音合成**: Edge-TTS
- **前端**: 原生 HTML/CSS/JS
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153
