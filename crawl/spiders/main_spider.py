import scrapy
from crawl.items import CrawledPageItem
from urllib.parse import urljoin


class MadhurSpider(scrapy.Spider):
    name = "madhur_spider"

    # FORCE SCRAPY TO LOAD PIPELINE EVEN WHEN USING runspider
    custom_settings = {
        'ITEM_PIPELINES': {
            'crawl.pipelines.SaveHTMLPipeline': 300,
        },
        'ROBOTSTXT_OBEY': False,
        'LOG_LEVEL': 'INFO'
    }

    def __init__(self, seed=None, max_pages=9, max_depth=2, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.start_urls = [seed] if seed else []
        self.max_pages = int(max_pages)
        self.max_depth = int(max_depth)
        self.visited = set()
        self.counter = 1

    def parse(self, response):
        if len(self.visited) >= self.max_pages:
            return

        self.visited.add(response.url)

        yield CrawledPageItem(
            url=response.url,
            html=response.text,
            filename=f"Madhur_{self.counter}.html"
        )
        self.counter += 1

        depth = response.meta.get("depth", 0)

        if depth < self.max_depth:
            for link in response.css("a::attr(href)").getall():

                if not link or link.startswith("#"):
                    continue
                if link.startswith("javascript:"):
                    continue
                if link.startswith("mailto:"):
                    continue

                absolute = urljoin(response.url, link)

                if not absolute.startswith("http"):
                    continue

                yield response.follow(
                    absolute,
                    callback=self.parse,
                    meta={"depth": depth + 1}
                )
