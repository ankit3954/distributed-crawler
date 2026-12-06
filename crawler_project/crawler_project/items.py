
from dataclasses import dataclass, field


@dataclass
class CrawlerProjectItem:
    url: str
    title: str
    price: str
    availability: str
