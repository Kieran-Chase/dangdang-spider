import pymysql
from pyecharts.charts import Bar
from pyecharts import options as opts

# 1. 连接数据库
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '15193651772Aa!',
    'db': 'dangdang_db',
    'charset': 'utf8mb4'
}


def create_chart():
    # 连接 MySQL
    conn = pymysql.connect(**db_config)
    cursor = conn.cursor()

    # 2. 查询书名和价格
    sql = "SELECT name, price FROM books"
    cursor.execute(sql)
    results = cursor.fetchall()
    conn.close()  # 查完就可以关掉连接了

    print(f">>> 从数据库查到了 {len(results)} 条数据，正在清洗...")

    # 3. 数据清洗（把 "¥69.80" 变成数字 69.80）
    data_list = []
    for row in results:
        name = row[0]
        price_str = row[1]

        # 去掉 '¥' 和 '￥' 符号
        clean_price = price_str.replace('¥', '').replace('￥', '')
        try:
            # 转成小数
            price_num = float(clean_price)
            data_list.append((name, price_num))
        except:
            pass  # 如果转换失败就跳过

    # 4. 排序并取前 15 名（按价格从高到低）
    # key=lambda x: x[1] 表示按价格排序，reverse=True 表示降序
    data_list.sort(key=lambda x: x[1], reverse=True)
    top_15 = data_list[:15]

    # 准备 X 轴（书名）和 Y 轴（价格）数据
    x_data = []
    y_data = []

    for item in top_15:
        book_name = item[0]
        # 如果书名太长，截取前 10 个字，后面加 "..."，防止图表太乱
        if len(book_name) > 10:
            book_name = book_name[:10] + "..."

        x_data.append(book_name)
        y_data.append(item[1])

    # 5. 开始画图
    bar = (
        Bar(init_opts=opts.InitOpts(width="1000px", height="600px"))  # 设置画布大小
        .add_xaxis(x_data)
        .add_yaxis("图书价格(元)", y_data, color="#5470c6")  # 设置柱子颜色
        .set_global_opts(
            title_opts=opts.TitleOpts(title="当当网 Python 图书价格 Top15", subtitle="数据来源：本地 MySQL 数据库"),
            xaxis_opts=opts.AxisOpts(axislabel_opts=opts.LabelOpts(rotate=45)),  # 让X轴文字倾斜 45 度
            toolbox_opts=opts.ToolboxOpts(),  # 显示工具箱（右上角的小图标）
        )
    )

    # 6. 生成网页文件
    output_file = "books_bar.html"
    bar.render(output_file)
    print(f">>> 绘图成功！文件已生成：{output_file}")
    print(">>> 请在 PyCharm 左侧找到该文件，右键 -> Open In -> Browser 查看。")


if __name__ == "__main__":
    create_chart()