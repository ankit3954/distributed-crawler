
from crawler_project.consistent_hash import ConsistentHash
from crawler_project.queue_manager import enqueue_url


workers = [
    "worker-1",
    "worker-2",
    "worker-3",
    "worker-4",
    "worker-5"
]

ring = ConsistentHash(workers, virtual_nodes=100)


def route_url(url):
    owner = ring.get_worker(url)

    enqueue_url(owner, url)

    print(f"URL assigned to {owner}: {url}")
