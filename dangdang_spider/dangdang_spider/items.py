# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy

class DangdangSpiderItem(scrapy.Item):
    name = scrapy.Field()     # 书名
    author = scrapy.Field()   # 作者
    price = scrapy.Field()    # 价格 (虽然这次不用，但留着防报错)
    comments = scrapy.Field() # 【新增】评论数