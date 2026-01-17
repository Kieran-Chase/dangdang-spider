# import scrapy
# from dangdang_spider.items import DangdangSpiderItem
#
#
# class DdSpider(scrapy.Spider):
#     name = 'dd'
#     allowed_domains = ['bang.dangdang.com']
#     # 【修改点1】这里一定要用 https，http 可能会被跳转或拦截
#     start_urls = ['https://bang.dangdang.com/books/bestsellers/01.00.00.00.00.00-recent7-0-0-1-1']
#
#     def parse(self, response):
#         # 提取 li 标签
#         li_list = response.xpath('//ul[@class="bang_list clearfix"]/li')
#
#         # 【调试信息】并在终端打印出来，看看找到了多少本书
#         print(f"====================== 找到了 {len(li_list)} 本书 ======================")
#
#         for li in li_list:
#             item = DangdangSpiderItem()
#
#             # 提取书名
#             item['name'] = li.xpath('./div[@class="name"]/a/@title').extract_first()
#
#             # 提取作者
#             item['author'] = li.xpath('./div[@class="publisher_info"][1]/a[1]/@title').extract_first()
#
#             # 提取价格
#             item['price'] = li.xpath('./div[@class="price"]/p/span[@class="price_n"]/text()').extract_first()
#
#             yield item


import scrapy
from dangdang_spider.items import DangdangSpiderItem


class DdSpider(scrapy.Spider):
    name = 'dd'
    allowed_domains = ['dangdang.com']
    # 改为搜索 "Python" 的页面，这个通常比较好抓
    start_urls = ['http://search.dangdang.com/?key=Python&act=input']

    def parse(self, response):
        # 搜索页面的结构和榜单页不一样，这里是新的 XPath
        # 找到商品列表
        li_list = response.xpath('//ul[@class="bigimg"]/li')

        print(f"====================== 成功找到 {len(li_list)} 本书 ======================")

        for li in li_list:
            item = DangdangSpiderItem()

            # 提取书名
            item['name'] = li.xpath('./a/@title').extract_first()

            # 提取作者 (搜索页作者在这个 span 里)
            item['author'] = li.xpath('./p[@class="search_book_author"]/span[1]/a/title').extract_first()

            # 如果上面那个提取不到，试一下直接取 text
            if not item['author']:
                item['author'] = li.xpath('./p[@class="search_book_author"]/span[1]/a/text()').extract_first()

            # 提取价格
            item['price'] = li.xpath('./p[@class="price"]/span[@class="search_now_price"]/text()').extract_first()

            yield item