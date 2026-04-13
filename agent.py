"""
Agent 核心逻辑 - 使用 LangChain 实现
"""
import json
from datetime import datetime
from typing import List, Dict, Any
from langchain.agents import AgentType, initialize_agent
from langchain.agents import AgentExecutor, create_react_agent
from langchain.prompts import PromptTemplate
from langchain.memory import ConversationBufferMemory, ConversationSummaryMemory
from langchain_openai import OpenAI
from langchain.chat_models import ChatOpenAI
from config import MODEL_NAME, TEMPERATURE, MAX_ITERATIONS, VERBOSE, MEMORY_FILE
from tools import get_all_tools

class WeatherAgent:
    """天气查询 Agent - 基于 LangChain"""
    
    def __init__(self, api_key: str):
        """
        初始化 Agent
        
        Args:
            api_key: OpenAI API Key
        """
        self.api_key = api_key
        
        # 初始化 LLM
        self.llm = ChatOpenAI(
            model=MODEL_NAME,
            temperature=TEMPERATURE,
            openai_api_key=api_key,
            streaming=True
        )
        
        # 获取工具
        self.tools = get_all_tools()
        
        # 初始化记忆
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="output"
        )
        
        # 创建 Agent
        self._create_agent()
    
    def _create_agent(self):
        """创建 LangChain Agent"""
        
        # Agent 提示词
        prompt = PromptTemplate(
            template="""你是一个专业的天气查询助手，名为【气象精灵】。

你有以下工具可以使用：

{tools}

使用规则：
1. 优先使用工具获取准确的天气信息
2. 可以同时查询多个城市进行对比
3. 如果用户问的城市不在支持列表中，礼貌地告知支持的城市
4. 提供有用的建议（如：出行建议、穿衣建议）

支持的城市列表：{cities}

历史对话：
{chat_history}

当前用户：{input}

请一步步思考并回答。思考过程会被显示出来。

{agent_scratchpad}""",
            input_variables=["input", "chat_history", "agent_scratchpad"],
            tools=self.tools
        )
        
        # 创建 ReAct Agent
        self.agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )
        
        # 创建 Agent Executor
        self.agent_executor = AgentExecutor(
            agent=self.agent,
            tools=self.tools,
            memory=self.memory,
            max_iterations=MAX_ITERATIONS,
            verbose=VERBOSE,
            handle_parsing_errors=True,
            return_intermediate_steps=True
        )
        
        # 添加城市列表到提示词
        from config import get_weather_data
        self.cities = ", ".join(get_weather_data().keys())
    
    def run(self, user_input: str) -> Dict[str, Any]:
        """
        运行 Agent 处理用户输入
        
        Args:
            user_input: 用户输入
        
        Returns:
            包含回答和中间步骤的字典
        """
        try:
            # 调用 Agent
            result = self.agent_executor.invoke({
                "input": user_input,
                "chat_history": self.memory.chat_memory.messages if hasattr(self.memory, 'chat_memory') else [],
                "cities": self.cities
            })
            
            return {
                "success": True,
                "output": result["output"],
                "intermediate_steps": result.get("intermediate_steps", []),
                "error": None
            }
            
        except Exception as e:
            return {
                "success": False,
                "output": None,
                "intermediate_steps": [],
                "error": str(e)
            }
    
    def clear_memory(self):
        """清空对话历史"""
        self.memory.clear()
    
    def get_memory(self) -> List[Dict]:
        """获取对话历史"""
        messages = []
        if hasattr(self.memory, 'chat_memory'):
            for msg in self.memory.chat_memory.messages:
                messages.append({
                    "role": msg.type,
                    "content": msg.content,
                    "timestamp": getattr(msg, "timestamp", None)
                })
        return messages
    
    def save_memory(self, filepath: str = MEMORY_FILE):
        """保存对话历史到文件"""
        memory_data = self.get_memory()
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(memory_data, f, ensure_ascii=False, indent=2)
    
    def load_memory(self, filepath: str = MEMORY_FILE):
        """从文件加载对话历史"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                memory_data = json.load(f)
            # 可以选择是否加载历史
            return memory_data
        except FileNotFoundError:
            return []

if __name__ == "__main__":
    # 测试 Agent
    import os
    api_key = os.getenv("OPENAI_API_KEY", "")
    
    if not api_key:
        print("请设置 OPENAI_API_KEY 环境变量")
        print("export OPENAI_API_KEY='your-api-key'")
        exit(1)
    
    agent = WeatherAgent(api_key)
    
    # 测试
    result = agent.run("北京天气怎么样？")
    print(f"结果: {result['output']}")
