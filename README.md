# LangChain 天气查询 Agent

一个完整的、可运行的天气查询 Agent，使用 LangChain 实现。

## 功能特性

- 🤖 基于 LangChain Agent
- 🌤️ 支持多城市天气查询
- 📝 对话历史记忆
- 🔄 ReAct 推理模式
- 📊 详细的思考过程展示

## 安装

```bash
pip install -r requirements.txt
```

## 配置

在 `config.py` 中设置 OpenAI API Key：

```bash
export OPENAI_API_KEY="your-api-key"
```

## 运行

```bash
python main.py
```

## 使用示例

```
==================================================
天气查询 Agent (输入 'quit' 退出)
==================================================

你: 北京今天天气怎么样？
思考: 我需要调用天气工具来获取北京的信息。

Agent: 北京今天晴天，26度，湿度45%。适合户外活动！

你: 上海呢？
Agent: 上海今天多云，28度，湿度60%。

你: 比较一下北京和广州
Agent: 北京和广州的天气对比：
- 北京：晴，26度，湿度45%
- 广州：雨，31度，湿度80%
```

## 项目结构

```
langchain_agent/
├── main.py          # 主程序入口
├── config.py        # 配置文件
├── tools.py        # 工具定义（LangChain格式）
├── agent.py        # Agent核心逻辑
├── memory.py       # 记忆管理
└── requirements.txt # 依赖
```

## 技术栈

- Python 3.10+
- LangChain
- LangChain OpenAI
- OpenAI GPT-4
