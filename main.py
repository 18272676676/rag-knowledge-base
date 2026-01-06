"""
知识库管理系统

功能：
1. 用户上传 .txt 或 .md 文件，系统将文件内容切片并存储到 MySQL 数据库。
2. 用户提问时，系统匹配关键词并调用大模型 API 返回答案。

依赖：
- FastAPI: 提供 Web 服务框架。
- mysql-connector-python: 连接 MySQL 数据库。
- Uvicorn: ASGI 服务器，用于运行 FastAPI。
"""
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import mysql.connector
from mysql.connector import Error
import os
from typing import List, Optional
import requests

# 创建 FastAPI 应用实例
app = FastAPI()

# 挂载静态文件目录，用于提供 HTML 页面
app.mount("/static", StaticFiles(directory="."), name="static")

# MySQL 数据库配置
# 注意：请根据实际环境修改数据库连接参数
DB_CONFIG = {
    "host": "117.72.188.95",        # 数据库主机地址
    "user": "root",            # 数据库用户名
    "password": "Weida&6676", # 数据库密码（请修改为实际密码）
    "database": "knowledge_base" # 数据库名称
}

# 大模型 API 配置
# 注意：请替换为实际的 API 端点和密钥
MODEL_API_ENDPOINT = "https://api.deepseek.com/v1/chat/completions"  # 大模型 API 端点地址
API_KEY = "sk-4b0f7c63d4cb47aab8ac30a7474e559e"  # API 认证密钥


def get_db_connection():
    """
    获取 MySQL 数据库连接
    
    该函数使用全局配置 DB_CONFIG 创建数据库连接。
    如果连接失败，会记录错误信息并抛出 HTTP 异常。
    
    Returns:
        mysql.connector.connection.MySQLConnection: 数据库连接对象
        
    Raises:
        HTTPException: 当数据库连接失败时抛出 500 错误
    """
    try:
        # 使用配置字典创建数据库连接
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        # 打印错误日志用于调试
        print(f"数据库连接失败: {e}")
        # 抛出 HTTP 异常供客户端处理
        raise HTTPException(status_code=500, detail="数据库连接失败")





@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """
    上传文件接口
    
    接收用户上传的 .txt 或 .md 文件，将文件内容按 1000 字符切片
    并存储到 MySQL 数据库的 text_chunks 表中。
    
    Args:
        file (UploadFile): 用户上传的文件对象，仅支持 .txt 和 .md 格式
        
    Returns:
        JSONResponse: 包含上传结果消息的 JSON 响应
        
    Raises:
        HTTPException: 当文件格式不支持或处理失败时抛出相应错误
    """
    # 验证文件格式，仅支持 .txt 和 .md 文件
    if not file.filename.endswith((".txt", ".md")):
        raise HTTPException(status_code=400, detail="仅支持 .txt 或 .md 文件")

    try:
        # 异步读取文件内容
        content = await file.read()
        # 将字节内容解码为 UTF-8 字符串
        content = content.decode("utf-8")
        
        # 将文件内容按每 1000 字符进行切片
        # 这样做可以提高搜索效率和匹配精度
        chunks = [content[i:i + 1000] for i in range(0, len(content), 1000)]

        # 获取数据库连接
        connection = get_db_connection()
        cursor = connection.cursor()
        
        # 遍历所有切片，逐个插入数据库
        for chunk in chunks:
            cursor.execute(
                "INSERT INTO text_chunks (file_name, chunk_text) VALUES (%s, %s)",
                (file.filename, chunk)
            )
        
        # 提交事务，确保数据持久化
        connection.commit()
        
        # 返回成功响应
        return JSONResponse(content={"message": "文件上传并切片成功"}, status_code=200)
        
    except Exception as e:
        # 捕获所有异常并返回 500 错误
        raise HTTPException(status_code=500, detail=f"文件处理失败: {e}")
    finally:
        # 确保数据库连接和游标被正确关闭
        cursor.close()
        connection.close()


def generate_search_keywords(question: str) -> list:
    """
    使用大模型生成多个搜索关键词
    
    Args:
        question (str): 用户的问题
        
    Returns:
        list: 搜索关键词列表
    """
    try:
        response = requests.post(
            MODEL_API_ENDPOINT,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "deepseek-chat",
                "messages": [
                    {
                        "role": "system",
                        "content": "你是一个搜索关键词生成助手。请根据用户的问题，生成3-5个最相关的搜索关键词。关键词应该能够帮助在知识库中找到相关信息。只返回关键词列表，每个关键词用逗号分隔，不要有其他说明文字。"
                    },
                    {
                        "role": "user",
                        "content": f"用户问题：{question}\n\n请生成搜索关键词："
                    }
                ],
                "temperature": 0.3,
                "max_tokens": 200
            }
        )
        
        response.raise_for_status()
        result = response.json()
        
        if "choices" in result and len(result["choices"]) > 0:
            keywords_text = result["choices"][0]["message"]["content"].strip()
            # 解析关键词，支持逗号、换行等分隔符
            keywords = [kw.strip() for kw in keywords_text.replace('\n', ',').split(',') if kw.strip()]
            return keywords
        else:
            # 如果生成失败，返回原始问题作为关键词
            return [question]
            
    except Exception as e:
        print(f"生成搜索关键词失败: {e}")
        return [question]


def search_knowledge_base(cursor, keywords: list) -> list:
    """
    使用多个关键词在知识库中搜索
    
    Args:
        cursor: 数据库游标
        keywords (list): 搜索关键词列表
        
    Returns:
        list: 匹配的文本片段列表
    """
    all_chunks = []
    seen_chunks = set()  # 用于去重
    
    for keyword in keywords:
        cursor.execute(
            "SELECT chunk_text FROM text_chunks WHERE chunk_text LIKE %s",
            (f"%{keyword}%",)
        )
        chunks = cursor.fetchall()
        
        for chunk in chunks:
            chunk_text = chunk["chunk_text"]
            # 使用文本的前50个字符作为去重标识
            chunk_id = chunk_text[:50]
            if chunk_id not in seen_chunks:
                seen_chunks.add(chunk_id)
                all_chunks.append(chunk_text)
    
    return all_chunks


@app.get("/ask")
async def ask_question(question: str):
    """
    提问接口
    
    使用大模型理解问题意图，生成多个搜索关键词，在知识库中检索相关信息，
    然后将检索到的信息聚合后调用大模型生成答案。
    
    Args:
        question (str): 用户的问题文本
        
    Returns:
        JSONResponse: 包含大模型生成答案的 JSON 响应
        
    Raises:
        HTTPException: 当搜索失败或 API 调用失败时抛出相应错误
    """
    try:
        # 第一步：使用大模型生成搜索关键词
        keywords = generate_search_keywords(question)
        print(f"生成的搜索关键词: {keywords}")
        
        # 第二步：获取数据库连接并搜索
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        # 使用多个关键词搜索知识库
        chunks = search_knowledge_base(cursor, keywords)
        
        # 如果没有找到匹配的内容，返回一个更友好的响应
        if not chunks:
            return JSONResponse(
                content={"message": "未找到匹配内容，请尝试其他关键词或上传相关文件"}, 
                status_code=200
            )

        # 第三步：准备调用大模型 API
        # 将所有匹配的文本片段合并作为上下文
        context = "\n\n---\n\n".join(chunks)
        print(f"检索到的上下文长度: {len(context)} 字符")
        
        # 第四步：发送聚合后的上下文到大模型生成答案
        response = requests.post(
            MODEL_API_ENDPOINT,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "deepseek-chat",
                "messages": [
                    {
                        "role": "system",
                        "content": "你是一个专业的知识库助手。请仔细阅读提供的上下文信息，基于这些信息回答用户的问题。如果上下文中没有相关信息，请明确说明。回答要准确、清晰、有条理。"
                    },
                    {
                        "role": "user",
                        "content": f"【知识库上下文】\n{context}\n\n【用户问题】\n{question}\n\n请基于上述上下文信息回答用户的问题："
                    }
                ],
                "temperature": 0.7,
                "max_tokens": 2000
            }
        )
        
        # 检查 HTTP 响应状态，如果失败则抛出异常
        response.raise_for_status()
        
        # 解析大模型的响应结果
        result = response.json()
        
        # 提取回答内容
        if "choices" in result and len(result["choices"]) > 0:
            answer = result["choices"][0]["message"]["content"]
            # 去除 Markdown 格式标记
            answer = answer.replace("**", "").replace("\n\n", "\n")
            return JSONResponse(content={"answer": answer}, status_code=200)
        else:
            raise HTTPException(status_code=500, detail="API 返回格式错误")
        
    except Exception as e:
        # 捕获所有异常并返回 500 错误
        raise HTTPException(status_code=500, detail=f"提问处理失败: {e}")
    finally:
        # 确保数据库连接和游标被正确关闭
        if 'cursor' in locals():
            cursor.close()
        if 'connection' in locals():
            connection.close()


