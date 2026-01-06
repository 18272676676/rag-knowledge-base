#!/bin/bash

# 知识库管理系统部署脚本
# 适用于 Linux 服务器

echo "========================================="
echo "  知识库管理系统 - 自动部署脚本"
echo "========================================="
echo ""

# 1. 检查 Python 环境
echo "📋 检查 Python 环境..."
if ! command -v python3 &> /dev/null; then
    echo "❌ 未找到 Python3，请先安装 Python3"
    exit 1
fi
echo "✅ Python3 版本: $(python3 --version)"
echo ""

# 2. 创建虚拟环境（可选）
echo "📋 配置 Python 虚拟环境..."
python3 -m venv venv
source venv/bin/activate
echo "✅ 虚拟环境已激活"
echo ""

# 3. 安装依赖
echo "📋 安装依赖..."
pip install -r requirements.txt
echo "✅ 依赖安装完成"
echo ""

# 4. 启动服务
echo "📋 启动服务..."
nohup python3 start_server.py > server.log 2>&1 &
echo "✅ 服务已启动，日志文件: server.log"
echo ""

echo "🚀 部署完成！"
echo "📦 创建虚拟环境..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ 虚拟环境创建成功"
else
    echo "✅ 虚拟环境已存在"
fi
echo ""

# 3. 激活虚拟环境
echo "🔧 激活虚拟环境..."
source venv/bin/activate
echo "✅ 虚拟环境已激活"
echo ""

# 4. 安装依赖
echo "📥 安装依赖包..."
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
echo "✅ 依赖安装完成"
echo ""

# 5. 检查数据库配置
echo "🗄️  检查数据库配置..."
echo "⚠️  请确保已修改 main.py 中的数据库配置："
echo "   - host: 数据库主机地址"
echo "   - user: 数据库用户名"
echo "   - password: 数据库密码"
echo "   - database: 数据库名称"
echo ""

# 6. 初始化数据库（可选）
#echo "💾 是否需要初始化数据库？(y/n)"
#read -r init_db
#if [ "$init_db" = "y" ]; then
#    echo "🔨 初始化数据库..."
#    python3 init_db.py
#    echo "✅ 数据库初始化完成"
#fi
#echo ""

# 7. 启动服务
echo "🚀 启动服务..."
echo "📁 服务地址: http://0.0.0.0:8001"
echo "📄 文件上传页面: http://117.72.188.95:8001/static/upload.html"
echo "❓ 问答测试页面: http://117.72.188.95:8001/static/ask.html"
echo ""
echo "按 Ctrl+C 停止服务"
echo ""

# 使用 uvicorn 启动服务，监听所有网络接口
uvicorn main:app --host 0.0.0.0 --port 8001
