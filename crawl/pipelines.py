import os

class SaveHTMLPipeline:
    def process_item(self, item, spider):
        base_dir = os.path.dirname(os.path.dirname(__file__))
        save_dir = os.path.join(base_dir, "crawl", "crawled_pages")
        os.makedirs(save_dir, exist_ok=True)
        path = os.path.join(save_dir, item["filename"])
        with open(path, "w", encoding="utf-8") as f:
            f.write(item["html"])
        return item
