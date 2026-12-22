---
"aws-sdk-s3": minor
---

fix(s3): harden TransferManager against failures, cancellation and changed files

A transfer that failed, was cancelled, or raced with a change to its file could leave broken data behind: a half-written destination file, an object made of two versions of a file, or a multipart upload nobody aborted. `download` now writes to a hidden file next to the destination and moves it into place once the whole object has arrived, an upload whose file changes while it is sent fails with the new `SourceFileChangedError`, and a cancelled async upload aborts its multipart upload.

```python
from capo_s3 import AsyncS3Client, AsyncTransferManager
from capo_s3.errors import SourceFileChangedError

async with AsyncS3Client(region="us-east-1") as s3:
    manager = AsyncTransferManager(
        s3,
        target_part_size_bytes=8 * 1024 * 1024,
        multipart_upload_threshold_bytes=16 * 1024 * 1024,
        multipart_download_type="part",
    )

    try:
        await manager.upload("video.mp4", "my-bucket", "video.mp4")
    except SourceFileChangedError:
        ...  # video.mp4 changed while it was being sent, and nothing was stored

    # copy.mp4 is replaced once the whole object has arrived. If the download
    # fails, the file is as it was before, or still missing
    await manager.download("my-bucket", "video.mp4", "copy.mp4")
```

Uploads raise `target_part_size_bytes` to S3's minimum of 5 MiB, and to what keeps a file within 10,000 parts. An empty file always goes up in one `put_object`, and a file over 5 GiB always in parts. An empty object now downloads in `"range"` mode too, where S3 answered `InvalidRange` before. A failed abort no longer replaces the error that failed the upload. `SourceFileChangedError` is a `TransferError`, the base of the errors the transfer manager raises itself; both are in `capo_s3.errors`. A destination that is not a regular file, such as `/dev/stdout`, is still written to directly.
