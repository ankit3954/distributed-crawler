
from crawler_project.url_utils import get_url_hash

from crawler_project.redis_client import (
    is_recently_processed,
    acquire_lock,
    release_lock
)


def process_url(url):
    url_hash = get_url_hash(url)

    if is_recently_processed(url_hash):
        print("Skipped: URL was recently processed")
        return None

    token = acquire_lock(url_hash)

    if not token:
        print("Skipped: URL is already being processed")
        return None

    if is_recently_processed(url_hash):
        print("Skipped: URL was recently processed")

        release_lock(url_hash, token)
        return None

    print("Lock acquired:", url)
    return token
