import scrapy

class CrawledPageItem(scrapy.Item):
    url = scrapy.Field()
    html = scrapy.Field()
    filename = scrapy.Field()
