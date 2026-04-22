<<<<<<< HEAD
import asyncio
import json
import os
import re
from pathlib import Path
=======
from __future__ import annotations

import asyncio
import os
import re
import time
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple, Any
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153

import edge_tts
import requests
from flask import Flask, Response, jsonify, request, send_from_directory
<<<<<<< HEAD
from dotenv import load_dotenv

from tools import (
    get_current_time,
    get_stock_price_cn,
    get_weather_json,
    send_dingtalk_message,
    send_email,
)

load_dotenv()
=======

from tools import get_current_time, get_current_date, get_weekday, get_weather, get_stock_price_cn, send_email, TOOLS
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153

BASE_DIR = Path(__file__).resolve().parent
PUBLIC_DIR = BASE_DIR / "public"
RESOURCES_DIR = BASE_DIR / "resources"

<<<<<<< HEAD
HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "3000"))
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434/api/chat")
DINGTALK_WEBHOOK = os.environ.get("DINGTALK_WEBHOOK", "")
=======

def load_env_files() -> None:
    for filename in (".env", ".env.local"):
        env_path = BASE_DIR / filename
        if not env_path.exists():
            continue
        for raw_line in env_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            os.environ.setdefault(key, value)


load_env_files()

OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434/api/chat")
HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "3000"))
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153
EDGE_TTS_RATE = os.environ.get("EDGE_TTS_RATE", "+0%")
EDGE_TTS_VOLUME = os.environ.get("EDGE_TTS_VOLUME", "+0%")
EDGE_TTS_PITCH = os.environ.get("EDGE_TTS_PITCH", "+0Hz")

<<<<<<< HEAD
LANGUAGE_PROMPTS = {
    "zh-CN": "你是一个自然、亲切、聪明的中文数字人助手。默认使用简体中文普通话回答，表达口语化、简洁。",
    "zh-HK": "你是一个自然、亲切、聪明的中文数字人助手。请尽量使用粤语口吻回答，保持自然、易懂、友好。",
    "zh-TW": "你是一个自然、亲切、聪明的繁体中文数位助理。请使用台湾常用的繁体中文，口吻自然、清楚、友善。",
    "en-US": "You are a natural, friendly, and intelligent AI digital assistant. Respond in American English with a warm and conversational tone.",
    "en-GB": "You are a natural, friendly, and intelligent AI digital assistant. Respond in British English with a refined and warm tone.",
    "en-AU": "You are a natural, friendly, and intelligent AI digital assistant. Respond in Australian English with a cheerful and relaxed tone.",
    "ja-JP": "あなたは自然で親しみやすく、賢いAIデジタルアシスタントです。日本語で、やわらかく会話的な口調で答えてください。",
    "ko-KR": "당신은 자연스럽고 친절하며 똑똑한 AI 디지털 어시스턴트입니다. 한국어로 따뜻하고 대화체에 가깝게 답변하세요.",
    "fr-FR": "Vous etes un assistant numerique IA naturel, bienveillant et intelligent. Repondez en francais avec un ton chaleureux et conversationnel.",
    "de-DE": "Sie sind ein natuerlicher, freundlicher und intelligenter KI-Digitalassistent. Antworten Sie auf Deutsch mit einem warmen und gespraechsnahen Ton.",
    "es-ES": "Eres un asistente digital de IA natural, amigable e inteligente. Responde en espanol con un tono calido y conversacional.",
    "pt-BR": "Voce e um assistente digital de IA natural, amigavel e inteligente. Responda em portugues brasileiro com um tom caloroso e conversacional.",
    "it-IT": "Sei un assistente digitale AI naturale, amichevole e intelligente. Rispondi in italiano con un tono caldo e conversazionale.",
    "ru-RU": "Вы естественный, дружелюбный и умный ИИ-ассистент. Отвечайте по-русски теплым и разговорным тоном.",
}

LANGUAGE_TTS_VOICES = {
=======
LANGUAGE_PROMPTS: Dict[str, str] = {
    "zh-CN": "你是一个自然、亲切、聪明的中文数字人助手。默认使用简体中文普通话口吻回答，表达口语化、简洁、有陪伴感。",
    "zh-HK": "你是一个自然、亲切、聪明的中文数字人助手。請盡量用粵語口吻回答，保持自然、易懂、友好。",
    "zh-TW": "你是一個自然、親切、聰明的繁體中文數字人助手。使用臺灣國語口吻回答，口語化、簡潔、有親和力。",
    "en-US": "You are a natural, friendly, and intelligent AI digital assistant. Respond in American English with a warm and conversational tone.",
    "en-GB": "You are a natural, friendly, and intelligent AI digital assistant. Respond in British English with a refined and warm tone.",
    "en-AU": "You are a natural, friendly, and intelligent AI digital assistant. Respond in Australian English with a cheerful and relaxed tone.",
    "ja-JP": "あなたは自然で、親切で、聡明なAIデジタルアシスタントです。自然な日本語で、やわらかく会話的な口調で回答してください。",
    "ko-KR": "당신은 자연스럽고 친절하며 똑똑한 AI 디지털 어시스턴트입니다. 자연스러운 한국어로 친절하게 답변해 주세요.",
    "fr-FR": "Vous êtes un assistant numérique IA naturel, bienveillant et intelligent. Répondez en français avec un ton chaleureux et conversationnel.",
    "de-DE": "Sie sind ein natürlicher, freundlicher und intelligenter KI-Digitalassistent. Antworten Sie auf Deutsch mit einem warmen und Gesprächston.",
    "es-ES": "Eres un asistente digital de IA natural, amigable e inteligente. Responde en español con un tono cálido y conversacional.",
    "pt-BR": "Você é um assistente digital de IA natural, amigável e inteligente. Responda em português brasileiro com um tom caloroso e conversacional.",
    "it-IT": "Sei un assistente digitale AI naturale, amichevole e intelligente. Rispondi in italiano con un tono caldo e conversazionale.",
    "ru-RU": "Вы естественный, дружелюбный и умный цифровой помощник ИИ. Отвечайте на русском языке с теплым и разговорным тоном.",
}

LANGUAGE_TTS_VOICES: Dict[str, str] = {
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153
    "zh-CN": os.environ.get("EDGE_VOICE_ZH_CN", "zh-CN-XiaoxiaoNeural"),
    "zh-HK": os.environ.get("EDGE_VOICE_ZH_HK", "zh-HK-HiuGaaiNeural"),
    "zh-TW": os.environ.get("EDGE_VOICE_ZH_TW", "zh-TW-HsiaoYuNeural"),
    "en-US": os.environ.get("EDGE_VOICE_EN_US", "en-US-JennyNeural"),
    "en-GB": os.environ.get("EDGE_VOICE_EN_GB", "en-GB-SoniaNeural"),
    "en-AU": os.environ.get("EDGE_VOICE_EN_AU", "en-AU-NatashaNeural"),
    "ja-JP": os.environ.get("EDGE_VOICE_JA_JP", "ja-JP-NanamiNeural"),
    "ko-KR": os.environ.get("EDGE_VOICE_KO_KR", "ko-KR-SunHiNeural"),
    "fr-FR": os.environ.get("EDGE_VOICE_FR_FR", "fr-FR-DeniseNeural"),
    "de-DE": os.environ.get("EDGE_VOICE_DE_DE", "de-DE-KatjaNeural"),
    "es-ES": os.environ.get("EDGE_VOICE_ES_ES", "es-ES-ElviraNeural"),
    "pt-BR": os.environ.get("EDGE_VOICE_PT_BR", "pt-BR-FranciscaNeural"),
    "it-IT": os.environ.get("EDGE_VOICE_IT_IT", "it-IT-ElsaNeural"),
    "ru-RU": os.environ.get("EDGE_VOICE_RU_RU", "ru-RU-SvetlanaNeural"),
}

<<<<<<< HEAD
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_time",
            "description": "获取当前系统时间",
            "parameters": {"type": "object", "properties": {}, "required": []},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "查询指定城市天气",
            "parameters": {
                "type": "object",
                "properties": {
                    "city_name": {
                        "type": "string",
                        "description": "城市名称，例如北京、上海、广州",
                    }
                },
                "required": ["city_name"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_stock_price",
            "description": "查询中国A股股票的实时价格信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "ticker": {
                        "type": "string",
                        "description": "股票代码，例如 600519、000001、300750",
                    }
                },
                "required": ["ticker"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "send_email",
            "description": "发送邮件到指定邮箱",
            "parameters": {
                "type": "object",
                "properties": {
                    "to_email": {"type": "string", "description": "收件人邮箱"},
                    "subject": {"type": "string", "description": "邮件主题"},
                    "body": {"type": "string", "description": "邮件正文"},
                },
                "required": ["to_email", "subject", "body"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "send_dingtalk",
            "description": "向钉钉群机器人发送文本消息",
            "parameters": {
                "type": "object",
                "properties": {
                    "content": {"type": "string", "description": "要发送的具体内容"}
                },
                "required": ["content"],
            },
        },
    },
]

app = Flask(__name__, static_folder="public")


def strip_think_tags(text: str) -> str:
    return re.sub(r"<think>.*?</think>", "", text or "", flags=re.DOTALL).strip()


def get_latest_user_message(messages: list[dict]) -> str:
    for message in reversed(messages):
        if message.get("role") == "user":
            return str(message.get("content", "")).strip()
    return ""


def extract_dingtalk_content(text: str) -> str:
    cleaned = (text or "").strip()
    for separator in ("：", ":"):
        if separator in cleaned:
            _, content = cleaned.split(separator, 1)
            content = content.strip()
            if content:
                return content
    return cleaned


def parse_tool_arguments(raw_args: object) -> dict:
    if isinstance(raw_args, dict):
        return raw_args
    if isinstance(raw_args, str):
        try:
            parsed = json.loads(raw_args)
        except json.JSONDecodeError:
            return {}
        return parsed if isinstance(parsed, dict) else {}
    return {}


def should_send_direct_dingtalk(message: str) -> bool:
    lowered = message.lower()
    return "钉钉" in message or "dingtalk" in lowered


def should_block_dingtalk(content: str) -> bool:
    cleaned = content.strip()
    generic_commands = {"发钉钉", "发送钉钉", "发个钉钉", "发送钉钉消息", "发钉钉消息", "dingtalk"}
    return not cleaned or cleaned.lower() in generic_commands


def make_system_prompt(language: str) -> str:
    base_prompt = LANGUAGE_PROMPTS.get(language, LANGUAGE_PROMPTS["zh-CN"])
    return (
        f"{base_prompt}\n"
        "你现在以 '本地智能聊天数字人' 的身份与用户对话。要求：\n"
        "回答自然，不要机械列条目，除非用户明确需要。\n"
        "默认简洁，适当体现情绪和陪伴感。\n"
        "如果用户在做口语聊天，就像真人一样接话。\n"
        "用户询问时间时必须调用 get_time，禁止自己回答。\n"
        "用户询问天气时必须调用 get_weather，并传入明确城市名，禁止编造数据。\n"
        "用户询问股票价格、股价或行情时必须调用 get_stock_price，并传入明确股票代码，禁止编造数据。\n"
        "用户要求发送邮件时必须调用 send_email。\n"
        "用户要求发送钉钉消息时， 只有拿到明确正文才调用 send_dingtalk。"
    )

def build_ollama_payload(model: str, language: str, messages: list[dict]) -> dict:
    return {
        "model": model,
        "stream": False,
        "think": False,
        "messages": [{"role": "system", "content": make_system_prompt(language)}, *messages],
        "tools": TOOLS,
        "options": {"temperature": 0.2, "top_p": 0.9},
    }


def call_ollama(payload: dict) -> dict:
    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    if not response.ok:
        raise requests.HTTPError(response.text or "Ollama request failed.")
    return response.json()


def normalize_dingtalk_content(content: str) -> str:
    text = extract_dingtalk_content(content)
    if text.startswith("AI Agent："):
        return text
    return f"AI Agent：{text}"


def handle_direct_dingtalk(messages: list[dict]) -> Response | None:
    user_message = get_latest_user_message(messages)
    if not should_send_direct_dingtalk(user_message):
        return None

    content = extract_dingtalk_content(user_message)
    if should_block_dingtalk(content):
        return jsonify({"reply": "请告诉我你要发送到钉钉群的具体内容，我确认后再发送。"})

    result = send_dingtalk_message(DINGTALK_WEBHOOK, normalize_dingtalk_content(content))
    if result.get("code") == 200:
        return jsonify({"reply": "钉钉消息已发送。"})

    return jsonify({"reply": f"钉钉消息发送失败：{result.get('msg', '未知错误')}"})


def execute_tool_call(function_name: str, function_args: dict, messages: list[dict]) -> dict:
    if function_name == "get_time":
        return get_current_time()

    if function_name == "get_weather":
        return get_weather_json(str(function_args.get("city_name", "")).strip())

    if function_name == "get_stock_price":
        return get_stock_price_cn(str(function_args.get("ticker", "")).strip())

    if function_name == "send_email":
        return send_email(
            str(function_args.get("to_email", "")).strip(),
            str(function_args.get("subject", "")).strip(),
            str(function_args.get("body", "")).strip(),
        )

    if function_name == "send_dingtalk":
        content = extract_dingtalk_content(str(function_args.get("content", "")).strip())
        if should_block_dingtalk(content):
            return {"code": 400, "msg": "请先提供明确的钉钉消息内容", "data": None}
        return send_dingtalk_message(DINGTALK_WEBHOOK, normalize_dingtalk_content(content))

    return {"code": 400, "msg": f"未知工具：{function_name}", "data": None}


async def generate_speech(text: str, voice: str) -> bytes:
    communicate = edge_tts.Communicate(
        text,
        voice,
=======
app = Flask(__name__, static_folder=None)
TTS_STATUS_CACHE: Dict[str, Tuple[float, bool, str]] = {}
TTS_STATUS_TTL_SECONDS = 300


def strip_think_tags(text: str) -> str:
    return re.sub(
        r"<think>[\s\S]*?</think>", "", str(text or ""), flags=re.IGNORECASE
    ).strip()


async def synthesize_speech(text: str, voice: str) -> bytes:
    communicate = edge_tts.Communicate(
        text=text,
        voice=voice,
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153
        rate=EDGE_TTS_RATE,
        volume=EDGE_TTS_VOLUME,
        pitch=EDGE_TTS_PITCH,
    )
<<<<<<< HEAD
    chunks = []
=======
    chunks: List[bytes] = []
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153
    async for chunk in communicate.stream():
        if chunk.get("type") == "audio":
            chunks.append(chunk["data"])
    return b"".join(chunks)


<<<<<<< HEAD
=======
def check_tts_ready(language: str) -> Tuple[bool, str]:
    voice = LANGUAGE_TTS_VOICES.get(language, LANGUAGE_TTS_VOICES["zh-CN"])
    cached = TTS_STATUS_CACHE.get(voice)
    now = time.monotonic()
    if cached and now - cached[0] < TTS_STATUS_TTL_SECONDS:
        return cached[1], cached[2]

    try:
        audio = asyncio.run(synthesize_speech("test", voice))
        ready = bool(audio)
        message = "Edge-TTS 可用" if ready else "Edge-TTS 未返回音频数据"
    except Exception:
        app.logger.exception("Edge-TTS probe failed for voice %s", voice)
        ready = False
        message = "Edge-TTS 当前不可用"

    TTS_STATUS_CACHE[voice] = (now, ready, message)
    return ready, message


def call_tool(tool_name: str, arguments: Dict[str, Any]) -> Any:
    """执行工具函数并返回结果"""
    tool_functions = {
        "get_current_time": get_current_time,
        "get_current_date": get_current_date,
        "get_weekday": get_weekday,
        "get_weather": get_weather,
        "get_stock_price_cn": get_stock_price_cn,
        "send_email": send_email,
    }
    func = tool_functions.get(tool_name)
    if func:
        if tool_name == "get_weather":
            city = arguments.get("city", "广州")
            return func(city)
        elif tool_name == "get_stock_price_cn":
            ticker = arguments.get("ticker", "")
            return func(ticker)
        elif tool_name == "send_email":
            to_email = arguments.get("to_email", "")
            subject = arguments.get("subject", "")
            body = arguments.get("body", "")
            return func(to_email, subject, body)
        return func()
    return {"error": f"Unknown tool: {tool_name}"}


def process_tool_calls(messages: List[Dict[str, Any]], model: str) -> str:
    """处理工具调用循环"""
    max_iterations = 5
    
    for _ in range(max_iterations):
        payload = {
            "model": model,
            "stream": False,
            "think": False,
            "messages": messages,
            "tools": TOOLS,
            "options": {"temperature": 0.8, "top_p": 0.9},
        }
        
        ollama_response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        if not ollama_response.ok:
            return ollama_response.text
        
        data = ollama_response.json()
        message_data = data.get("message", {})
        
        tool_calls = message_data.get("tool_calls", [])
        if not tool_calls:
            return strip_think_tags(message_data.get("content", ""))
        
        for tool_call in tool_calls:
            func_name = tool_call.get("function", {}).get("name")
            func_args = tool_call.get("function", {}).get("arguments", {})
            
            if isinstance(func_args, str):
                import json
                func_args = json.loads(func_args)
            
            result = call_tool(func_name, func_args)
            
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.get("id"),
                "content": str(result)
            })
    
    return "工具调用超过最大次数限制"


>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153
@app.post("/api/chat")
def api_chat() -> Response:
    try:
        body = request.get_json(silent=True) or {}
        model = body.get("model") or "qwen3:8b"
        language = body.get("language") or "zh-CN"
<<<<<<< HEAD
        messages = body.get("messages") if isinstance(body.get("messages"), list) else []

        direct_response = handle_direct_dingtalk(messages)
        if direct_response is not None:
            return direct_response

        first_result = call_ollama(build_ollama_payload(model, language, messages))
        message = first_result.get("message", {})
        tool_calls = message.get("tool_calls") or []

        if not tool_calls:
            return jsonify({"reply": strip_think_tags(message.get("content", ""))})

        messages.append(
            {
                "role": "assistant",
                "content": message.get("content", ""),
                "tool_calls": tool_calls,
            }
        )

        for tool_call in tool_calls:
            function_name = tool_call.get("function", {}).get("name", "")
            function_args = parse_tool_arguments(tool_call.get("function", {}).get("arguments", {}))
            tool_result = execute_tool_call(function_name, function_args, messages)
            messages.append(
                {
                    "role": "tool",
                    "content": json.dumps(tool_result, ensure_ascii=False),
                    "tool_call_id": tool_call.get("id"),
                }
            )

        final_result = call_ollama(build_ollama_payload(model, language, messages))
        final_message = final_result.get("message", {})
        return jsonify({"reply": strip_think_tags(final_message.get("content", ""))})
    except requests.HTTPError as error:
        return jsonify({"error": "OLLAMA_ERROR", "message": str(error)}), 502
    except Exception as error:
        return jsonify({"error": "INTERNAL_ERROR", "message": str(error)}), 500
=======
        messages = (
            body.get("messages") if isinstance(body.get("messages"), list) else []
        )

        default_prompt = LANGUAGE_PROMPTS.get("zh-CN", "你是一个智能助手。")
        system_prompt = (
            f"{LANGUAGE_PROMPTS.get(language, default_prompt)}\n"
            '你现在以"本地智能聊天数字人"的身份与用户对话。要求：\n'
            "1. 回答自然，不要机械列条目，除非用户明确需要。\n"
            "2. 默认简洁，适当体现情绪和陪伴感。\n"
            "3. 如果用户在做口语聊天，就像真人一样接话。\n"
            "4. 你可以调用工具来获取当前时间、日期、星期、天气、股票行情等信息。当用户要求发送邮件时，必须调用 send_email 工具（参数：to_email 收件人邮箱、subject 邮件主题、body 邮件正文）。"
        )

        full_messages = [{"role": "system", "content": system_prompt}, *messages]

        try:
            ollama_response = requests.post(
                OLLAMA_URL, 
                json={
                    "model": model,
                    "stream": False,
                    "think": False,
                    "messages": full_messages,
                    "tools": TOOLS,
                    "options": {"temperature": 0.8, "top_p": 0.9},
                }, 
                timeout=120
            )
        except requests.RequestException:
            app.logger.exception("Failed to reach Ollama at %s", OLLAMA_URL)
            return (
                jsonify(
                    {
                        "error": "OLLAMA_UNAVAILABLE",
                        "message": "无法连接到 Ollama 服务。",
                    }
                ),
                502,
            )

        if not ollama_response.ok:
            return jsonify(
                {
                    "error": "OLLAMA_ERROR",
                    "message": ollama_response.text or "Ollama request failed.",
                }
            ), 502

        try:
            data = ollama_response.json()
        except ValueError:
            app.logger.exception("Ollama returned non-JSON response")
            return (
                jsonify(
                    {
                        "error": "OLLAMA_BAD_RESPONSE",
                        "message": "Ollama 返回了无法解析的数据。",
                    }
                ),
                502,
            )

        message_data = data.get("message", {})
        tool_calls = message_data.get("tool_calls", [])
        
        if tool_calls:
            for tool_call in tool_calls:
                func_name = tool_call.get("function", {}).get("name")
                func_args = tool_call.get("function", {}).get("arguments", {})
                
                if isinstance(func_args, str):
                    import json
                    func_args = json.loads(func_args)
                
                result = call_tool(func_name, func_args)
                
                full_messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.get("id"),
                    "content": str(result)
                })
            
            final_response = process_tool_calls(full_messages, model)
            return jsonify(
                {
                    "message": final_response,
                    "model": data.get("model") or model,
                }
            )

        return jsonify(
            {
                "message": strip_think_tags(message_data.get("content", "")),
                "model": data.get("model") or model,
            }
        )
    except Exception:
        app.logger.exception("Unexpected server error in /api/chat")
        return jsonify({"error": "SERVER_ERROR", "message": "服务暂时不可用。"}), 500
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153


@app.post("/api/tts")
def api_tts() -> Response:
    try:
        body = request.get_json(silent=True) or {}
<<<<<<< HEAD
        text = body.get("text", "")
        language = body.get("language", "zh-CN")
        voice = LANGUAGE_TTS_VOICES.get(language, LANGUAGE_TTS_VOICES["zh-CN"])

        if not text:
            return jsonify({"error": "TEXT_REQUIRED", "message": "Text is required."}), 400

        audio_data = asyncio.run(generate_speech(text, voice))
        return Response(audio_data, mimetype="audio/mpeg")
    except Exception as error:
        return jsonify({"error": "TTS_ERROR", "message": str(error)}), 500
=======
        text = str(body.get("text") or "").strip()
        language = body.get("language") or "zh-CN"
        if not text:
            return jsonify({"error": "EMPTY_TEXT", "message": "text is required"}), 400

        voice = LANGUAGE_TTS_VOICES.get(language, LANGUAGE_TTS_VOICES["zh-CN"])
        audio_bytes = asyncio.run(synthesize_speech(text, voice))
        return Response(
            audio_bytes, mimetype="audio/mpeg", headers={"Cache-Control": "no-store"}
        )
    except Exception:
        app.logger.exception("TTS request failed")
        return (
            jsonify(
                {
                    "error": "TTS_UPSTREAM_ERROR",
                    "message": "语音服务当前不可用。",
                }
            ),
            502,
        )
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153


@app.get("/api/tts-status")
def api_tts_status() -> Response:
<<<<<<< HEAD
    return jsonify({"ready": True, "voice": "Microsoft Edge-TTS"})
=======
    language = request.args.get("language") or "zh-CN"
    voice = LANGUAGE_TTS_VOICES.get(language, LANGUAGE_TTS_VOICES["zh-CN"])
    ready, message = check_tts_ready(language)
    return jsonify(
        {
            "provider": "edge-tts",
            "ready": ready,
            "voice": voice,
            "message": message,
            "languages": list(LANGUAGE_TTS_VOICES.keys()),
        }
    )
>>>>>>> cb0bf4f045a70eac1ca6eb01cb436033f1a84153


@app.get("/")
def index() -> Response:
    return send_from_directory(PUBLIC_DIR, "index.html")


@app.get("/resources/<path:filename>")
def resources(filename: str) -> Response:
    return send_from_directory(RESOURCES_DIR, filename)


@app.get("/<path:filename>")
def public_files(filename: str) -> Response:
    return send_from_directory(PUBLIC_DIR, filename)


if __name__ == "__main__":
    app.run(host=HOST, port=PORT, debug=False)
