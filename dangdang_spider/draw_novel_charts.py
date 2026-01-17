import pymysql
from pyecharts.charts import Bar
from pyecharts import options as opts

DB_CONFIG = {'host': 'localhost', 'user': 'root', 'password': '15193651772Aa!', 'db': 'dangdang_db', 'charset': 'utf8mb4'}


def draw():
    # 1. 读数据
    conn = pymysql.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute("SELECT name, comments FROM novels")
    data = cursor.fetchall()
    conn.close()

    print(f">>> 从数据库读取到 {len(data)} 条数据，开始清洗...")

    clean_data = []
    for row in data:
        name = row[0]
        comment_str = row[1]  # "1089条评论"

        if comment_str:
            # 【清洗逻辑】去掉 '条评论'，转成数字
            clean_num_str = comment_str.replace('条评论', '')
            try:
                num = int(clean_num_str)
                clean_data.append((name, num))
            except:
                pass

    # 2. 排序 (按热度降序)
    clean_data.sort(key=lambda x: x[1], reverse=True)
    top_10 = clean_data[:10]

    # 3. 准备画图数据
    x_data = []
    y_data = []
    for item in top_10:
        # 书名截断
        short_name = item[0][:8] + "..." if len(item[0]) > 8 else item[0]
        x_data.append(short_name)
        y_data.append(item[1])

    # 4. 生成图表
    bar = (
        Bar(init_opts=opts.InitOpts(width="1000px", height="600px"))
        .add_xaxis(x_data)
        .add_yaxis("评论热度", y_data, color="#c23531")
        .set_global_opts(
            title_opts=opts.TitleOpts(title="当当网畅销小说热度 Top10", subtitle="数据来源：MySQL数据库"),
            xaxis_opts=opts.AxisOpts(axislabel_opts=opts.LabelOpts(rotate=45)),
            toolbox_opts=opts.ToolboxOpts()
        )
    )
    bar.render("novels_bar.html")
    print(">>> 可视化报表已生成：novels_bar.html")


if __name__ == '__main__':
    draw()