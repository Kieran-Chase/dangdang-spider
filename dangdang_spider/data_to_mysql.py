import pymysql
import json

# 1. 数据库连接配置
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '15193651772Aa!',
    'charset': 'utf8mb4'
}

try:
    # 2. 连接 MySQL 服务
    conn = pymysql.connect(**db_config)
    cursor = conn.cursor()
    print(">>> 数据库连接成功！")

    # 3. 创建数据库（如果不存在）
    cursor.execute("CREATE DATABASE IF NOT EXISTS dangdang_db DEFAULT CHARSET utf8mb4 COLLATE utf8mb4_general_ci;")
    cursor.execute("USE dangdang_db;")  # 切换到该数据库

    # 4. 创建数据表 books（如果不存在）
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS books (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        author VARCHAR(255),
        price VARCHAR(50)
    );
    """
    cursor.execute(create_table_sql)
    print(">>> 数据表 books 准备就绪！")

    # 5. 读取 books.json 文件
    with open('books.json', 'r', encoding='utf-8') as f:
        books_data = json.load(f)

    # 6. 遍历并插入数据
    insert_sql = "INSERT INTO books (name, author, price) VALUES (%s, %s, %s)"

    count = 0
    for book in books_data:
        # 使用参数化查询防止 SQL 注入，同时处理特殊字符
        cursor.execute(insert_sql, (book['name'], book['author'], book['price']))
        count += 1

    conn.commit()  # 提交事务
    print(f">>> 成功插入 {count} 条数据到 MySQL 数据库！")

    # 7. 验证查询：打印数据库里的前 5 条数据看看
    print("\n--- 正在验证数据库内容 (前5条) ---")
    cursor.execute("SELECT * FROM books LIMIT 5;")
    results = cursor.fetchall()
    for row in results:
        print(row)

except Exception as e:
    print(f"发生错误: {e}")
    conn.rollback()  # 出错回滚

finally:
    # 8. 关闭连接
    if 'cursor' in locals(): cursor.close()
    if 'conn' in locals(): conn.close()
    print("\n>>> 数据库连接已关闭。")