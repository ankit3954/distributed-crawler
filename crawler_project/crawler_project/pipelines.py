from elasticsearch import Elasticsearch
from datetime import datetime, timezone


class ElasticsearchPipeline:

    def open_spider(self, spider):
        self.es = Elasticsearch("http://localhost:9200")

    def process_item(self, item, spider):
        price = float(item["price"].replace("£", ""))

        document = {
            "title": item["title"],
            "price": price,
            "availability": item["availability"].strip(),
            "url": item["url"],
            "crawled_at": datetime.now(timezone.utc)
        }

        self.es.index(
            index="books",
            id=item["url"],
            document=document
        )

        return item

    def close_spider(self, spider):
        self.es.close()