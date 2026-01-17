# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy

class DangdangSpiderItem(scrapy.Item):
    # 定义需要爬取的字段
    name = scrapy.Field()   # 书名
    author = scrapy.Field() # 作者
    price = scrapy.Field()  # 价格