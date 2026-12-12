---
description: "Cache S3 downloads with HTTP conditional requests, so an unchanged object is not downloaded, and billed, twice."
---

Every download from S3 is billed as data transfer out, about 0.09 USD per GB, so a 5 GB object costs about 0.45 USD each time it is fetched. S3 supports HTTP conditional requests: send the `ETag` you already have as `If-None-Match`, and if the object has not changed S3 answers `304 Not Modified` with no body and no transfer charge. With the [zapros](https://zapros.dev) cache middleware the SDK does this for you: the first download is stored locally, every later download is a cheap revalidation, and the body is transferred again only when the object changed.

## Setup

Install the cache:

```bash
uv add "zapros[caching]>=0.26"                    # sync clients
uv add "zapros[caching]>=0.26" "hishel[async]"    # Async* clients
```

Then pass a `CacheMiddleware` as the client's HTTP handler:

```python
from hishel import AsyncSqliteStorage, CacheOptions
from zapros import AsyncStdNetworkHandler, CacheMiddleware

from capo_s3 import AsyncS3Client

cache = CacheMiddleware(
    AsyncStdNetworkHandler(),
    # S3 requests carry an Authorization header, which a shared cache must not store: use a private one
    rfc=CacheOptions(shared=False),
    # defaults to hishel_cache_v2.db in the working directory. max_size (default 1 GiB) caps the whole cache:
    # a larger response is never stored, and least recently used entries are evicted to stay under it
    storage=AsyncSqliteStorage(database_path="s3-cache.db", max_size=20 * 1024**3),
)

async with AsyncS3Client(http_handler=cache) as s3:
    async with s3.get_object("bucket", "big.bin") as response:  # 200: downloaded and stored
        async for chunk in response["body"]:
            ...

    async with s3.get_object("bucket", "big.bin") as response:  # 304: body served from the cache
        async for chunk in response["body"]:
            ...
```

## What happens on the wire

| Download | Request | Response | Transfer billed |
|---|---|---|---|
| first | `GET /big.bin` | `200`, 5 GB body | 5 GB |
| later, object unchanged | `GET /big.bin` + `If-None-Match: "<etag>"` | `304`, no body | none |
| later, object changed | `GET /big.bin` + `If-None-Match: "<etag>"` | `200`, new body, stored | new size |

## With a sync client

```python
from hishel import CacheOptions, SqliteStorage
from zapros import CacheMiddleware, StdNetworkHandler

from capo_s3 import S3Client

cache = CacheMiddleware(
    StdNetworkHandler(),
    rfc=CacheOptions(shared=False),
    storage=SqliteStorage(database_path="s3-cache.db", max_size=20 * 1024**3),
)

with S3Client(http_handler=cache) as s3:
    with s3.get_object("bucket", "big.bin") as response:
        for chunk in response["body"]:
            ...
```

## Making S3 revalidate every download

Make sure the cache asks S3 on every download. Without a `Cache-Control` header on the object, the cache may serve a stored copy without checking. Set the header on the object:

```python
await s3.put_object("bucket", "big.bin", body=data, cache_control="no-cache")
```

## Seeing what the cache did

An interceptor can read what the cache did for each operation:

```python
async def cache_log(request, next):
    response = await next(request)
    print(response.response.context["caching"])  # {'from_cache': True, 'revalidated': True, 'stored': False}
    return response


async with AsyncS3Client(http_handler=cache, operation_interceptors=[cache_log]) as s3:
    ...
```

## Limitations

- Only `GET` and `HEAD` responses are cached. Every other operation goes straight to S3.
- The cache key is the URL. Range requests (`range=`) bypass the cache.
- A `304` is still a GET request, billed per thousand requests. Only the transfer is free.
- Entries stay until the cache outgrows `max_size`, which evicts the least recently used ones. `AsyncSqliteStorage(default_ttl=86400)` also drops them after that many seconds.
- Passing `if_none_match=` yourself is not a substitute: a `304` has no S3 error body, so the operation raises `UnknownServiceError`.
