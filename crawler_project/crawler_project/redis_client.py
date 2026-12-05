import redis

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

import redis
import uuid

redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

LOCK_TTL = 60

ACQUIRE_LOCK_SCRIPT = """
if redis.call('SET', KEYS[1], ARGV[1], 'NX', 'EX', ARGV[2]) then
    return 1
else
    return 0
end
"""

RENEW_LOCK_SCRIPT = """
if redis.call('GET', KEYS[1]) == ARGV[1] then
    return redis.call('EXPIRE', KEYS[1], ARGV[2])
else
    return 0
end
"""

RELEASE_LOCK_SCRIPT = """
if redis.call('GET', KEYS[1]) == ARGV[1] then
    return redis.call('DEL', KEYS[1])
else
    return 0
end
"""


def acquire_lock(url_hash):
    token = str(uuid.uuid4())
    key = f"crawl:lock:{url_hash}"

    acquired = redis_client.eval(
        ACQUIRE_LOCK_SCRIPT,
        1,
        key,
        token,
        LOCK_TTL
    )

    return token if acquired else None


def renew_lock(url_hash, token):
    key = f"crawl:lock:{url_hash}"

    return redis_client.eval(
        RENEW_LOCK_SCRIPT,
        1,
        key,
        token,
        LOCK_TTL
    )


def release_lock(url_hash, token):
    key = f"crawl:lock:{url_hash}"

    return redis_client.eval(
        RELEASE_LOCK_SCRIPT,
        1,
        key,
        token
    )

RECENT_TTL = 300


def is_recently_processed(url_hash):
    key = f"crawl:recent:{url_hash}"
    return redis_client.exists(key) == 1


def mark_as_processed(url_hash):
    key = f"crawl:recent:{url_hash}"
    redis_client.set(key, "completed", ex=RECENT_TTL)