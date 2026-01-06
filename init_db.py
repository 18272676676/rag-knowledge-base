"""
数据库初始化脚本

用于创建 knowledge_base 数据库和 text_chunks 表
"""

import mysql.connector
from mysql.connector import Error

# 数据库配置（不包含数据库名）
DB_CONFIG = {
    "host": "117.72.188.95",
    "user": "root",
    "password": "Weida&6676"  # 请修改为实际密码
}

def create_database_and_table():
    """创建数据库和表"""
    connection = None
    cursor = None
    
    try:
        print("🔗 连接到 MySQL 服务器...")
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        # 创建数据库
        print("📊 创建数据库 'knowledge_base'...")
        cursor.execute("CREATE DATABASE IF NOT EXISTS knowledge_base")
        cursor.execute("USE knowledge_base")
        
        # 创建表
        print("📋 创建表 'text_chunks'...")
        create_table_query = """
        CREATE TABLE IF NOT EXISTS text_chunks (
            id INT AUTO_INCREMENT PRIMARY KEY,
            file_name VARCHAR(255) NOT NULL,
            chunk_text TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            INDEX idx_file_name (file_name),
            INDEX idx_chunk_text (chunk_text(255))
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        """
        cursor.execute(create_table_query)
        
        # 提交更改
        connection.commit()
        print("✅ 数据库和表创建成功！")
        
        # 显示表结构
        print("\n📝 表结构:")
        cursor.execute("DESCRIBE text_chunks")
        for row in cursor.fetchall():
            print(f"  {row[0]}: {row[1]} {row[2]} {row[3]} {row[4]}")
            
    except Error as e:
        print(f"❌ 数据库操作失败: {e}")
        
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
        print("🔌 数据库连接已关闭")

if __name__ == "__main__":
    print("🚀 开始初始化数据库...")
    # create_database_and_table()