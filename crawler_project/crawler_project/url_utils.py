from hashlib import sha256
from w3lib.url import canonicalize_url


def get_url_hash(url):
    canonical_url = canonicalize_url(url)

    return sha256(
        canonical_url.encode("utf-8")
    ).hexdigest()