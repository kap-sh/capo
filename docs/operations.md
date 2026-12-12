---
description: "Wait for a resource to reach a state, iterate over every page of a result, and create presigned URLs."
---

## Waiters

A waiter calls an operation over and over until a resource reaches a state, such as a new bucket existing. Operations that have waiters get a `wait_until_*` method.

### Waiting for a resource

```python
from capo_s3 import AsyncS3Client


async with AsyncS3Client() as s3:
    await s3.create_bucket("my-bucket")
    await s3.wait_until_bucket_exists("my-bucket", max_wait_time=300)
```

The method takes the operation's arguments, and returns the output of its last call. `max_wait_time` is required, in seconds. `min_delay` and `max_delay` bound the pause between calls.

### Timeouts and failures

| Error | Raised when |
| --- | --- |
| `WaiterTimeoutError` | `max_wait_time` passed before the resource reached the state |
| `WaiterFailedError` | The resource reached a state the waiter treats as failure |

Both are in `capo_<service>.errors`.

## Pagination

Operations that return results a page at a time get an `iter_*` method, which requests the next page as you iterate. It is an async iterator on `Async*` clients and a plain iterator on sync ones.

### Items or pages

When the service's model names the list being paged through, `iter_*` yields its items one by one. Otherwise it yields whole pages. The return type tells you which:

```python
from capo_s3 import AsyncS3Client


async with AsyncS3Client() as s3:
    # items: one Bucket at a time
    async for bucket in s3.iter_list_buckets():
        print(bucket.get("name"))

    # pages: one ListObjectsV2Output at a time
    async for page in s3.iter_list_objects_v2("my-bucket"):
        for obj in page.get("contents", []):
            print(obj.get("key"))
```

### Page size and starting point

`iter_*` takes the operation's arguments, so the page size (`max_buckets` for `list_buckets`) and a token to start from (`continuation_token`) work as they do on the operation.

## Presigning

A presigned URL lets someone without AWS credentials make one specific request, such as downloading an object, until the URL expires. Operations that support it get a `presigned_*` method.

### Creating a presigned URL

```python
from capo_s3 import AsyncS3Client


async with AsyncS3Client() as s3:
    url = await s3.presigned_get_object("my-bucket", "report.csv", expire_in=3600)
```

The method takes the operation's arguments, plus `expire_in`, in seconds, 3600 by default. The URL is signed with the client's credentials and stops working when they do, so a URL signed with temporary credentials expires with them.

### Supported operations

S3 supports `presigned_get_object`, `presigned_put_object`, `presigned_head_object`, `presigned_delete_object` and `presigned_upload_part`.

> **Note**
> Smithy models don't indicate which operations support presigning, so presigned methods are added by maintainers rather than the code generator. If you notice an operation that should support presigning but has no `presigned_` method, please [open an issue](https://github.com/kap-sh/capo/issues).
