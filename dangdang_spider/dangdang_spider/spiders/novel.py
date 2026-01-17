import scrapy
from dangdang_spider.items import DangdangSpiderItem


class NovelSpider(scrapy.Spider):
    name = 'novel'
    allowed_domains = ['dangdang.com']
    # 【修改点】改用搜索页面，搜索关键词“小说”
    start_urls = ['http://search.dangdang.com/?key=小说&act=input']

    def parse(self, response):
        # 搜索页的书籍列表 XPath
        li_list = response.xpath('//ul[@class="bigimg"]/li')

        print(f"=== 正在爬取小说搜索结果，发现 {len(li_list)} 本书 ===")

        for li in li_list:
            item = DangdangSpiderItem()

            # 1. 书名
            item['name'] = li.xpath('./a/@title').extract_first()

            # 2. 作者 (尝试从 title 属性或 text 内容获取)
            item['author'] = li.xpath('./p[@class="search_book_author"]/span[1]/a/title').extract_first()
            if not item['author']:
                item['author'] = li.xpath('./p[@class="search_book_author"]/span[1]/a/text()').extract_first()

            # 3. 价格
            item['price'] = li.xpath('./p[@class="price"]/span[@class="search_now_price"]/text()').extract_first()

            # 4. 【关键】评论数 (例如 "12345条评论")
            item['comments'] = li.xpath(
                './p[@class="search_star_line"]/a[@class="search_comment_num"]/text()').extract_first()

            yield item