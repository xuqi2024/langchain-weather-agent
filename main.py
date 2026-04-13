#!/usr/bin/env python3
"""
天气查询 Agent - 主程序
使用 LangChain 实现，支持对话、工具调用、记忆管理

作者: xuqi2024
日期: 2026-04-13
"""

import os
import sys
import json
from datetime import datetime

from config import MODEL_NAME, VERBOSE
from agent import WeatherAgent

def print_banner():
    """打印欢迎横幅"""
    banner = """
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║            🌤️  LangChain 天气查询 Agent  🌤️                    ║
║                                                                  ║
║     基于 LangChain ReAct 模式的智能天气助手                        ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
"""
    print(banner)

def print_help():
    """打印帮助信息"""
    help_text = """
╔══════════════════════════════════════════════════════════════════╗
║                        命令帮助                               ║
╠══════════════════════════════════════════════════════════════════╣
║  quit / exit      - 退出程序                                 ║
║  clear            - 清空对话历史                             ║
║  history          - 查看对话历史                             ║
║  help             - 显示帮助信息                             ║
║  cities           - 显示支持的城市列表                        ║
║                                                                  ║
║  示例问题:                                                      ║
║    • 北京今天天气怎么样？                                       ║
║    • 上海和广州的天气对比                                      ║
║    • 给杭州未来3天的预报                                      ║
║    • 北京适合穿什么衣服？                                       ║
╚══════════════════════════════════════════════════════════════════╝
"""
    print(help_text)

def print_welcome():
    """打印欢迎信息"""
    welcome = """
【气象精灵】您好！我是您的天气查询助手 🌤️

我可以帮您：
  🌡️  查询城市当前天气
  📊  对比多个城市天气
  📅  查看未来天气预报
  💡  提供出行建议

支持的城市：北京、上海、广州、深圳、成都、杭州、武汉、西安、南京、重庆

请输入您的问题，输入 'help' 查看更多命令。
"""
    print(welcome)

def main():
    """主函数"""
    # 检查 API Key
    api_key = os.getenv("OPENAI_API_KEY", "")
    
    if not api_key:
        print("❌ 错误：请设置 OPENAI_API_KEY 环境变量")
        print()
        print("设置方法：")
        print("  Linux/macOS:  export OPENAI_API_KEY='your-api-key'")
        print("  Windows:     set OPENAI_API_KEY=your-api-key")
        print()
        print("或者直接在代码中修改 config.py 文件")
        sys.exit(1)
    
    # 打印横幅
    print_banner()
    
    # 初始化 Agent
    try:
        print("🔄 正在初始化 Agent...")
        agent = WeatherAgent(api_key)
        print("✅ Agent 初始化成功！")
        print()
    except Exception as e:
        print(f"❌ Agent 初始化失败: {str(e)}")
        sys.exit(1)
    
    # 打印欢迎信息
    print_welcome()
    
    # 主循环
    while True:
        try:
            # 获取用户输入
            user_input = input("\n👤 你: ").strip()
            
            # 处理空输入
            if not user_input:
                continue
            
            # 处理退出命令
            if user_input.lower() in ['quit', 'exit', '退出', 'q']:
                print("\n【气象精灵】再见！祝您生活愉快！👋\n")
                break
            
            # 处理帮助命令
            if user_input.lower() in ['help', '帮助', 'h', '？']:
                print_help()
                continue
            
            # 处理清空历史
            if user_input.lower() in ['clear', '清空', 'reset']:
                agent.clear_memory()
                print("【气象精灵】对话历史已清空\n")
                continue
            
            # 处理查看历史
            if user_input.lower() in ['history', '历史', '记录']:
                history = agent.get_memory()
                if not history:
                    print("【气象精灵】暂无对话历史\n")
                else:
                    print("【气象精灵】对话历史：")
                    for i, msg in enumerate(history[-10:], 1):
                        role = "用户" if msg.get("role") == "user" else "助手"
                        content = msg.get("content", "")[:100]
                        print(f"  {i}. [{role}] {content}...")
                print()
                continue
            
            # 处理显示城市列表
            if user_input.lower() in ['cities', '城市', 'city']:
                from config import get_weather_data
                cities = ", ".join(sorted(get_weather_data().keys()))
                print(f"【气象精灵】支持的城市：{cities}\n")
                continue
            
            # 处理普通问题
            print()
            print("【气象精灵】思考中...")
            if VERBOSE:
                print("-" * 50)
            
            result = agent.run(user_input)
            
            if result["success"]:
                print()
                print("【气象精灵】" + result["output"])
                
                # 显示中间步骤（可选）
                if VERBOSE and result["intermediate_steps"]:
                    print()
                    print("📝 执行步骤：")
                    for i, step in enumerate(result["intermediate_steps"], 1):
                        tool = step.get("tool", "unknown")
                        tool_input = str(step.get("tool_input", ""))[:50]
                        output = str(step.get("output", ""))[:100]
                        print(f"  {i}. {tool}({tool_input}...) → {output}...")
                    print("-" * 50)
            else:
                print()
                print(f"【气象精灵】抱歉，出错了: {result['error']}")
                print("请稍后再试或换个问题\n")
            
            print()
            
        except KeyboardInterrupt:
            print("\n\n【气象精灵】再见！祝您生活愉快！👋\n")
            break
        except EOFError:
            print("\n\n【气象精灵】再见！👋\n")
            break
        except Exception as e:
            print(f"\n❌ 发生错误: {str(e)}\n")
            continue

if __name__ == "__main__":
    main()
