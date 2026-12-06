from crawler_project.redis_client import redis_client
    

def enqueue_url(worker, url):
    key = f"crawler:queue:{worker}"
    redis_client.lpush(key, url)


def dequeue_url(worker):
    key = f"crawler:queue:{worker}"
    result = redis_client.brpop(key, timeout=5)
    if result:
        return result[1]

    return None