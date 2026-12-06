
import sys

from crawler_project.queue_manager import dequeue_url
from crawler_project.url_processor import process_url
from crawler_project.url_utils import get_url_hash
from crawler_project.redis_client import release_lock


worker_name = sys.argv[1]

print(f"{worker_name} started...")

while True:
    url = dequeue_url(worker_name)

    if not url:
        continue

    # Acquire lock
    token = process_url(url)

    if not token:
        continue

    url_hash = get_url_hash(url)

    try:
        print(f"{worker_name} processing: {url}")

        # TODO: Crawl webpage using Scrapy
        # TODO: Index webpage into Elasticsearch
        # TODO: Mark URL as processed in Redis

        print(f"{worker_name} completed: {url}")

    except Exception as error:
        print(f"Processing failed: {error}")

    finally:
        release_lock(url_hash, token)
        print(f"Lock released: {url}")
