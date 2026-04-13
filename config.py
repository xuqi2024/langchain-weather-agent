"""
配置文件
"""
import os

# OpenAI API Key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# 模型配置
MODEL_NAME = "gpt-4"
TEMPERATURE = 0.7

# Agent 配置
MAX_ITERATIONS = 10
VERBOSE = True

# 记忆配置
MEMORY_FILE = "conversation_history.json"
MAX_MEMORY = 20

# 工具配置
WEATHER_DATA = {
    "北京": {"temp": 26, "weather": "晴", "humidity": 45, "wind": "东北风2级"},
    "上海": {"temp": 28, "weather": "多云", "humidity": 60, "wind": "东南风3级"},
    "广州": {"temp": 31, "weather": "雨", "humidity": 80, "wind": "南风4级"},
    "深圳": {"temp": 30, "weather": "雷阵雨", "humidity": 75, "wind": "西南风3级"},
    "成都": {"temp": 22, "weather": "阴", "humidity": 65, "wind": "北风2级"},
    "杭州": {"temp": 27, "weather": "晴", "humidity": 50, "wind": "东风2级"},
    "武汉": {"temp": 29, "weather": "晴转多云", "humidity": 55, "wind": "东南风2级"},
    "西安": {"temp": 25, "weather": "晴", "humidity": 40, "wind": "东北风1级"},
    "南京": {"temp": 26, "weather": "多云", "humidity": 58, "wind": "东风3级"},
    "重庆": {"temp": 24, "weather": "小雨", "humidity": 70, "wind": "西风2级"},
}

def get_weather_data():
    """获取天气数据源"""
    return WEATHER_DATA
