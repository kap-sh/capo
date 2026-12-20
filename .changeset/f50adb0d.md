---
"aws-sdk-s3": minor
---

feat(s3): presign `ListObjectVersions`

`presigned_list_object_versions` returns a URL that lists the versions of the objects in a bucket, usable without AWS credentials. It takes the same arguments as `list_object_versions`, plus `expire_in`, the number of seconds the URL stays valid (3600 by default).

```python
from capo_s3 import AsyncS3Client

async with AsyncS3Client(region="us-east-1") as s3:
    url = await s3.presigned_list_object_versions("my-bucket", prefix="logs/", expire_in=900)
    # https://my-bucket.s3.us-east-1.amazonaws.com/?...&prefix=logs%2F&versions=&X-Amz-Signature=...
```

A GET to the URL returns the XML that S3 sends, not a parsed response. `request_payer`, `expected_bucket_owner` and `optional_object_attributes` are signed as headers, so whoever uses the URL has to send the same headers with it.
