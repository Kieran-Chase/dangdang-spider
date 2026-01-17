import pymysql
import json

# 【请修改密码】
DB_CONFIG = {'host': 'localhost', 'user': 'root', 'password': '15193651772Aa!', 'db': 'dangdang_db', 'charset': 'utf8mb4'}


def save():
    print(">>> [Step 1] 连接数据库...")
    conn = pymysql.connect(**DB_CONFIG)
    cursor = conn.cursor()

    # 1. 建新表 novels (包含评论字段)
    cursor.execute("DROP TABLE IF EXISTS novels")  # 为了演示方便，先删旧表
    cursor.execute("""
        CREATE TABLE novels (
            id INT AUTO_INCREMENT PRIMARY KEY, 
            name VARCHAR(255), 
            author VARCHAR(255), 
            comments VARCHAR(100)
        )
    """)
    print(">>> [Step 2] 表 novels 创建成功")

    # 2. 读取 json
    with open('novels.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 3. 插入数据
    sql = "INSERT INTO novels (name, author, comments) VALUES (%s, %s, %s)"
    count = 0
    for book in data:
        cursor.execute(sql, (book['name'], book['author'], book['comments']))
        count += 1

    conn.commit()
    print(f">>> [Step 3] 成功插入 {count} 条数据！")

    # 验证一下
    cursor.execute("SELECT name, comments FROM novels LIMIT 3")
    print(">>> [Step 4] 数据库前3条数据验证：", cursor.fetchall())
    conn.close()


if __name__ == '__main__':
    save()