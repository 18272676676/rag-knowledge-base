"""
知识库服务启动脚本

使用方法:
1. 确保 MySQL 数据库已启动并创建了 knowledge_base 数据库
2. 修改 main.py 中的数据库配置
3. 运行此脚本启动服务
4. 在浏览器中打开 upload.html 进行文件上传测试
"""

import uvicorn
import os
import sys

def main():
    """启动 FastAPI 服务器"""
    print("🚀 启动知识库管理系统...")
    print("📁 服务地址: http://localhost:8000")
    print("📄 文件上传页面: http://localhost:8000/static/upload.html")
    print("❓ 问答测试页面: http://localhost:8000/static/ask.html")
    print("📖 API 文档: http://localhost:8000/docs")
    print("\n按 Ctrl+C 停止服务\n")
    
    # 启动 FastAPI 应用
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # 开发模式，代码修改后自动重启
        log_level="info"
    )

if __name__ == "__main__":
    main()