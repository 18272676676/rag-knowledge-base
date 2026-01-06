# 知识库管理系统 - 部署指南

## 📦 项目文件清单

```
knowledge_base/
├── main.py              # 主程序文件（FastAPI 应用）
├── init_db.py           # 数据库初始化脚本
├── start_server.py      # 服务启动脚本
├── deploy.sh            # Linux 部署脚本
├── deploy.bat           # Windows 部署脚本
├── requirements.txt     # Python 依赖包列表
├── upload.html          # 文件上传页面
├── ask.html             # 问答测试页面
└── README.md            # 项目说明文档
```

## 🚀 快速部署

### 方式一：使用自动部署脚本（推荐）

#### Linux 服务器
```bash
# 1. 上传项目文件到服务器
# 2. 进入项目目录
cd knowledge_base

# 3. 给部署脚本添加执行权限
chmod +x deploy.sh

# 4. 运行部署脚本
./deploy.sh
```

#### Windows 服务器
```cmd
# 1. 进入项目目录
cd knowledge_base

# 2. 运行部署脚本
deploy.bat
```

### 方式二：手动部署

#### 1. 安装依赖
```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# 安装依赖包
pip install -r requirements.txt
```

#### 2. 配置数据库
编辑 `main.py` 文件，修改数据库连接配置：
```python
DB_CONFIG = {
    "host": "你的数据库地址",
    "user": "数据库用户名",
    "password": "数据库密码",
    "database": "knowledge_base"
}
```

#### 3. 初始化数据库
```bash
python init_db.py
```

#### 4. 启动服务
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## 🔧 配置说明

### 数据库配置
- **host**: MySQL 数据库服务器地址
- **user**: 数据库用户名
- **password**: 数据库密码
- **database**: 数据库名称（默认为 knowledge_base）

### 大模型 API 配置
在 `main.py` 中修改：
```python
MODEL_API_ENDPOINT = "https://api.deepseek.com/v1/chat/completions"
API_KEY = "你的API密钥"
```

## 🌐 访问地址

服务启动后，可通过以下地址访问：

- **API 服务**: http://服务器IP:8000
- **文件上传页面**: http://服务器IP:8000/static/upload.html
- **问答测试页面**: http://服务器IP:8000/static/ask.html

## 📋 API 接口

### 1. 上传文件
- **接口**: POST /upload
- **参数**: file (文件对象)
- **支持格式**: .txt, .md

### 2. 提问
- **接口**: GET /ask
- **参数**: question (问题文本)
- **返回**: JSON 格式的答案

## 🔒 安全建议

1. **修改默认密码**: 修改数据库密码和 API 密钥
2. **使用 HTTPS**: 生产环境建议配置 SSL 证书
3. **防火墙设置**: 限制 8000 端口的访问权限
4. **定期备份**: 定期备份数据库数据

## 🐛 常见问题

### 1. 数据库连接失败
- 检查数据库服务是否启动
- 验证数据库配置是否正确
- 确认网络连接是否正常

### 2. 依赖安装失败
- 使用国内镜像源：`pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple`
- 升级 pip：`pip install --upgrade pip`

### 3. 端口被占用
- 修改启动端口：`uvicorn main:app --host 0.0.0.0 --port 8001`
- 查找并关闭占用端口的进程

## 📞 技术支持

如遇到问题，请检查：
1. Python 版本是否为 3.7+
2. MySQL 版本是否为 5.7+
3. 网络连接是否正常
4. 日志输出中的错误信息
