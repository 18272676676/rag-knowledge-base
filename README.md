# 知识库管理系统

一个基于 FastAPI 的简单知识库管理系统，支持文件上传和智能问答。

## 功能特性

- 📁 支持 .txt 和 .md 文件上传
- 🔍 自动文件内容切片（每 1000 字符）
- 💾 MySQL 数据库存储
- 🤖 集成大模型 API 进行智能问答
- 🌐 Web 界面操作
- 📖 完整的 API 文档

## 快速开始

### 1. 环境准备

确保已安装以下依赖：

```bash
pip install fastapi uvicorn mysql-connector-python requests
```

### 2. 数据库配置

1. 确保 MySQL 服务已启动
2. 修改 `main.py` 和 `init_db.py` 中的数据库配置：

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "yourpassword",  # 修改为你的 MySQL 密码
    "database": "knowledge_base"
}
```

3. 初始化数据库：

```bash
python init_db.py
```

### 3. 配置大模型 API

修改 `main.py` 中的 API 配置：

```python
MODEL_API_ENDPOINT = "YOUR_MODEL_API_ENDPOINT"  # 你的大模型 API 地址
API_KEY = "YOUR_API_KEY"  # 你的 API 密钥
```

### 4. 启动服务

```bash
python start_server.py
```

或者直接使用 uvicorn：

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 5. 访问界面

服务启动后，可以通过以下地址访问：

- 🌐 服务主页: http://localhost:8000
- 📁 文件上传页面: http://localhost:8000/static/upload.html
- ❓ 问答测试页面: http://localhost:8000/static/ask.html
- 📖 API 文档: http://localhost:8000/docs

## 使用说明

### 文件上传

1. 打开 http://localhost:8000/static/upload.html
2. 选择 .txt 或 .md 文件
3. 点击"上传文件"按钮
4. 系统会自动将文件内容切片并存储到数据库

### 问答测试

1. 打开 http://localhost:8000/static/ask.html
2. 在文本框中输入问题
3. 点击"提交问题"按钮
4. 系统会搜索相关内容并调用大模型 API 生成答案

## API 接口

### 上传文件

```http
POST /upload
Content-Type: multipart/form-data

参数:
- file: 上传的文件（.txt 或 .md）
```

### 提问

```http
GET /ask?question=你的问题

参数:
- question: 用户问题
```

## 项目结构

```
knowledge_base/
├── main.py              # FastAPI 主应用
├── init_db.py          # 数据库初始化脚本
├── start_server.py     # 服务启动脚本
├── upload.html         # 文件上传页面
├── ask.html           # 问答测试页面
└── README.md          # 项目说明文档
```

## 注意事项

1. **数据库配置**: 请确保 MySQL 服务正在运行，并正确配置连接参数
2. **API 配置**: 需要配置有效的大模型 API 端点和密钥
3. **文件格式**: 目前仅支持 .txt 和 .md 格式文件
4. **文件大小**: 建议上传的文件大小不超过 10MB
5. **字符编码**: 文件必须使用 UTF-8 编码

## 故障排除

### 数据库连接失败

- 检查 MySQL 服务是否启动
- 验证用户名和密码是否正确
- 确认数据库是否存在

### 文件上传失败

- 检查文件格式是否为 .txt 或 .md
- 确认文件大小是否合理
- 检查文件编码是否为 UTF-8

### 问答无响应

- 检查大模型 API 配置是否正确
- 验证 API 密钥是否有效
- 确认网络连接是否正常

## 扩展功能

可以考虑添加的功能：

- 支持更多文件格式（PDF、Word 等）
- 添加用户认证系统
- 实现更智能的文本切片算法
- 添加文件管理功能（删除、更新等）
- 实现批量文件上传
- 添加搜索历史记录

## 许可证

MIT License