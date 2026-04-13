#!/bin/bash
# 安装脚本

echo "==================================="
echo "  LangChain 天气 Agent 安装脚本"
echo "==================================="

# 检查 Python 版本
python3 --version || { echo "请先安装 Python 3.10+"; exit 1; }

# 创建虚拟环境（可选）
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
    source venv/bin/activate
fi

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
echo "安装依赖..."
pip install -r requirements.txt

# 检查 API Key
if [ -z "$OPENAI_API_KEY" ]; then
    echo ""
    echo "==================================="
    echo "请设置 OpenAI API Key:"
    echo "export OPENAI_API_KEY='your-api-key'"
    echo "==================================="
fi

echo ""
echo "==================================="
echo "  安装完成！"
echo "==================================="
echo ""
echo "运行方法："
echo "  source venv/bin/activate"
echo "  python main.py"
echo ""
