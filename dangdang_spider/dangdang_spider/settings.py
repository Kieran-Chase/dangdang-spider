# Scrapy settings for dangdang_spider project

BOT_NAME = "dangdang_spider"

SPIDER_MODULES = ["dangdang_spider.spiders"]
NEWSPIDER_MODULE = "dangdang_spider.spiders"

# 1.【修改点】不遵守 robots.txt 规则，否则很多网站爬不了
ROBOTSTXT_OBEY = False

# 2.【修改点】取消注释并添加 User-Agent，伪装成谷歌浏览器
USER_AGENT = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'

# 并发请求数（默认16，不用改）
CONCURRENT_REQUESTS = 16

# 下载延迟（防止爬太快被封，这里保持你原文件的设置或稍微慢一点）
DOWNLOAD_DELAY = 1

# 禁用 Cookie（有些网站需要禁用，这里默认注释掉即可，不用管）
#COOKIES_ENABLED = False

# 默认请求头
#DEFAULT_REQUEST_HEADERS = {
#   "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
#   "Accept-Language": "en",
#}

# 管道配置（如果后面要用pipelines处理数据，这里要取消注释，本次实验暂不需要，保持原样即可）
#ITEM_PIPELINES = {
#    "dangdang_spider.pipelines.DangdangSpiderPipeline": 300,
#}

# 编码格式设置
FEED_EXPORT_ENCODING = "utf-8"