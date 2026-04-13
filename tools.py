"""
工具定义 - 使用 LangChain 的 Tool 格式
"""
from langchain.tools import Tool
from langchain_community.utilities import WikipediaAPIWrapper
from config import get_weather_data

def get_weather(city: str) -> str:
    """
    获取城市当前天气
    
    Args:
        city: 城市名称（如：北京、上海、广州）
    
    Returns:
        天气信息字符串，包含温度、天气状况、湿度、风力
    """
    weather_data = get_weather_data()
    
    city_normalized = city.strip().replace("市", "").replace("县", "")
    
    for name, data in weather_data.items():
        if city_normalized in name or name in city_normalized:
            return (
                f"【{name}天气】\n"
                f"  🌡️ 温度: {data['temp']}°C\n"
                f"  🌤️ 天气: {data['weather']}\n"
                f"  💧 湿度: {data['humidity']}%\n"
                f"  🌬️ 风力: {data['wind']}"
            )
    
    available_cities = ", ".join(weather_data.keys())
    return f"未找到【{city}】的天气数据。\n支持的城市：{available_cities}"

def get_weather_forecast(city: str, days: int = 3) -> str:
    """
    获取天气预报
    
    Args:
        city: 城市名称
        days: 预报天数（默认3天，最多7天）
    
    Returns:
        天气预报字符串
    """
    weather_data = get_weather_data()
    days = min(days, 7)
    
    city_normalized = city.strip().replace("市", "").replace("县", "")
    
    for name, data in weather_data.items():
        if city_normalized in name or name in city_normalized:
            forecasts = []
            base_temp = data['temp']
            for i in range(days):
                temp = base_temp + (i - 1) * 2
                forecasts.append(
                    f"  第{i+1}天: {temp}°C, {data['weather']}"
                )
            
            return (
                f"【{name}{days}天预报】\n" + 
                "\n".join(forecasts)
            )
    
    available_cities = ", ".join(weather_data.keys())
    return f"未找到【{city}】的天气数据。\n支持的城市：{available_cities}"

def compare_weather(cities: str) -> str:
    """
    比较多个城市的天气
    
    Args:
        cities: 城市名称，用逗号分隔（如：北京，上海，广州）
    
    Returns:
        多个城市的天气对比信息
    """
    weather_data = get_weather_data()
    city_list = [c.strip() for c in cities.split(",")]
    
    results = []
    for city in city_list:
        city_normalized = city.replace("市", "").replace("县", "")
        for name, data in weather_data.items():
            if city_normalized in name or name in city_normalized:
                results.append(
                    f"【{name}】{data['weather']}, {data['temp']}°C, "
                    f"湿度{data['humidity']}%, {data['wind']}"
                )
                break
        else:
            results.append(f"【{city}】未找到数据")
    
    header = "=" * 40
    return f"{header}\n" + "\n".join(results) + f"\n{header}"

def get_supported_cities() -> str:
    """
    获取支持的城市列表
    
    Returns:
        支持查询的城市名称列表
    """
    weather_data = get_weather_data()
    cities = ", ".join(sorted(weather_data.keys()))
    return f"【支持的城市】\n{cities}"

def search_info(query: str) -> str:
    """
    搜索信息（使用维基百科）
    
    Args:
        query: 搜索关键词
    
    Returns:
        搜索结果摘要
    """
    try:
        wikipedia = WikipediaAPIWrapper()
        result = wikipedia.run(query)
        if result:
            return f"【搜索结果: {query}】\n{result[:500]}..."
        return f"未找到关于【{query}】的相关信息"
    except Exception as e:
        return f"搜索出错: {str(e)}"

def get_all_tools():
    """
    获取所有工具（LangChain Tool 列表）
    
    Returns:
        List[Tool] - LangChain 格式的工具列表
    """
    tools = [
        Tool(
            name="get_weather",
            func=get_weather,
            description="""获取城市当前天气。输入城市名称（字符串），返回该城市的天气信息。
            支持的城市：北京、上海、广州、深圳、成都、杭州、武汉、西安、南京、重庆。
            例子输入：北京
            例子输出：【北京天气】温度: 26°C, 天气: 晴, 湿度: 45%, 风力: 东北风2级"""
        ),
        Tool(
            name="get_weather_forecast",
            func=get_weather_forecast,
            description="""获取城市天气预报。输入城市名称和预报天数，返回该城市未来几天的天气预报。
            默认预报3天，最多7天。
            例子输入：北京, 3
            例子输出：【北京3天预报】第1天: 26°C, 晴..."""
        ),
        Tool(
            name="compare_weather",
            func=compare_weather,
            description="""比较多个城市的天气。输入多个城市名称，用逗号分隔。
            例子输入：北京, 上海, 广州
            例子输出：【北京】26°C晴 | 【上海】28°C多云 | 【广州】31°C雨"""
        ),
        Tool(
            name="get_supported_cities",
            func=get_supported_cities,
            description="""获取支持查询天气的城市列表。无需输入参数。
            返回所有支持的城市名称。"""
        ),
        Tool(
            name="search_info",
            func=search_info,
            description="""搜索信息。使用维基百科搜索相关内容。
            适合查询城市介绍、术语解释等。
            例子输入：北京
            例子输出：关于北京的百科信息..."""
        ),
    ]
    return tools

if __name__ == "__main__":
    # 测试工具
    print("测试 get_weather:")
    print(get_weather("北京"))
    print()
    print("测试 compare_weather:")
    print(compare_weather("北京,上海"))
    print()
    print("测试 get_supported_cities:")
    print(get_supported_cities())
