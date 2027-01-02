# S3 transfers with Capo

Use the transfer manager for files on disk, whole-object copies, directories, progress, or resume. For small in-memory uploads, use `await s3.put_object(bucket, key, body=b"hello")`. For one byte range, use `s3.get_object` with `range=`.

## Start with the simplest call

Keep the client open for the whole transfer. Every setting has a default. Up to 10 S3 requests run at once.

```python
from capo_s3 import AsyncS3Client, AsyncTransferManager

async def main():
    async with AsyncS3Client() as s3, AsyncTransferManager(s3) as manager:
        await manager.upload("video.mp4", "my-bucket", "video.mp4", content_type="video/mp4")
        await manager.download("my-bucket", "video.mp4", "copy.mp4")
        await manager.copy("my-bucket", "video.mp4", "other-bucket", "video.mp4")
```

Always use the manager as a context manager, so its resources are cleaned up. The sync `TransferManager` keeps threads, and leaving the block ends them. Where a block doesn't fit, call `await manager.aclose()`, or `manager.close()` for sync. Leave every `download_iter` block first, and don't use the manager afterwards.

Run the snippets below inside that block. For sync code use `S3Client` and `TransferManager`, regular `with` and `for`, and omit `await`.

| Call | Result |
| --- | --- |
| `upload(source, bucket, key)` | `PutObjectOutput` or `CompleteMultipartUploadOutput` |
| `download(bucket, key, destination)` | Writes the file and returns `None` |
| `copy(source_bucket, source_key, bucket, key)` | `CopyObjectOutput` or `CompleteMultipartUploadOutput` |

Use `source_version_id` to copy a specific version. Copies preserve metadata and tags by default. Set `metadata_directive="REPLACE"` or `tagging_directive="REPLACE"` to supply replacements. Multipart copies normally need permission to read source tags. They omit annotations and have no checkpoint API.

## Tune only when needed

| Keyword argument | Default |
| --- | --- |
| `max_concurrency` | `10` |
| `target_part_size_bytes` | `8 * 1024**2` |
| `multipart_upload_threshold_bytes` | `8 * 1024**2` |
| `multipart_download_type` | `"part"` |

- `max_concurrency` limits the S3 requests in flight over all transfers of one manager, so share one manager. Less than 1 counts as 1. With 1, a transfer moves one part at a time, in order. Uploads hold up to that many parts in memory. For one call, `transfer_config_overrides={"max_concurrency": 2}` can only lower a transfer's share. In a directory it caps each file.
- A client opens at most 10 connections per host by default. `max_concurrency` above 10 doesn't help without more, and waiting uploads still hold their part in memory. Pass `http_handler=AsyncStdNetworkHandler(http1={"max_connections_per_host": 36})` from `zapros` to `AsyncS3Client` for `max_concurrency=32`. Use `StdNetworkHandler` with `S3Client`.
- Nonempty uploads switch to multipart at the threshold. A single PUT buffers the file. Empty files always use a single PUT. Copies that fit in one part use a single copy. Above 5 GiB, both uploads and copies use multipart.
- Choose a positive target up to 5 GiB and a nonnegative threshold. Multipart uploads and copies raise the target to at least 5 MiB and enough to stay within 10,000 parts.
- `"part"` fetches the original upload parts. `"range"` requests spans of the target size even for a single-PUT object. Both fetch in parallel, but an object uploaded in one request is one `"part"`. Some S3-compatible stores such as RustFS send no part count, and then `"part"` fetches one part at a time. For a per-call override, pass `transfer_config_overrides={"multipart_download_type": "range"}`.
- `config_overrides` controls the S3 client. Resume methods use the saved part settings and the manager's `max_concurrency`, and do not accept `transfer_config_overrides`.

## Report progress

```python
async with manager.upload_iter("video.mp4", "my-bucket", "video.mp4") as upload:
    async for event in upload:
        print(event.transferred_bytes, event.total_bytes)
result = upload.output
```

**Let the loop finish even at 100%.** Breaking on the final event can abort a multipart upload. Read `output` after successful context exit. Early exit attempts to abort an unfinished multipart transfer unless an upload checkpoint was supplied.

Use the same pattern for `copy_iter` and `resume_upload_iter`. A `Transferred` event reports `bytes` for this step and cumulative `transferred_bytes`. Events come in the order parts finish.

`download_iter(bucket, key)` takes no destination. It yields `Downloaded` chunks with `data`, absolute `offset`, `transferred_bytes` and `total_bytes`. Iterated directly, it fetches one part at a time and gives chunks in order. Buffer only small objects.

```python
from io import BytesIO

buffer = BytesIO()
async for event in manager.download_iter("my-bucket", "preview.png"):
    buffer.seek(event.offset)
    buffer.write(event.data)
data = buffer.getvalue()
```

If that loop may exit early, wrap its iterator in `contextlib.aclosing` (`contextlib.closing` for sync).

Enter it to fetch parts in parallel. **Chunks then come in any order**, so write each at its `offset`. Leaving the block stops the rest, so it needs no `aclosing`.

```python
with open("copy.mp4", "wb") as f:
    async with manager.download_iter("my-bucket", "video.mp4") as events:
        async for event in events:
            f.seek(event.offset)
            f.write(event.data)
```

**Never use the same client inside a loop over an entered `download_iter`**, through any manager or directly. The parts can hold all its connections, so the call can wait forever. Use another client or do that work after the block. After a step raises, even from a timeout, the next step raises `TransferError`. For large files, prefer `download`.

## Resume uploads

Capo fills a checkpoint in place and clears it on success. Use a private state file per source, bucket and key. Allow one writer per file. This example resumes a failed upload on the next run.

```python
import json
from pathlib import Path

from capo_s3 import UploadCheckpoint

state = Path("video.upload.json")
checkpoint: UploadCheckpoint = json.loads(state.read_text()) if state.exists() else {}
try:
    if "request" in checkpoint:
        await manager.resume_upload(checkpoint)
    else:
        await manager.upload("video.mp4", "my-bucket", "video.mp4", checkpoint=checkpoint)
finally:
    if "request" in checkpoint:
        temp = state.with_name(state.name + ".tmp")
        temp.write_text(json.dumps(checkpoint))
        temp.replace(state)
    else:
        state.unlink(missing_ok=True)
```

- Treat a checkpoint as opaque: save it and pass it back. Read only `request`, `upload_id`, `destination` and `temporary_file`. The other fields can change in any release.
- For crash recovery, also save snapshots during iteration. A hard stop can skip `finally`. Both upload and download checkpoints omit `sse_customer_key`. Pass it again on resume.
- Resume skips recorded upload parts. If the source changed between attempts, Capo starts over. A change during an active upload can raise `SourceFileChangedError`.
- S3 charges for retained parts. To abandon a checkpointed multipart upload, check for `upload_id`, set `req = checkpoint["request"]` and call `await s3.abort_multipart_upload(bucket=req["bucket"], key=req["key"], upload_id=checkpoint["upload_id"])`. Remove saved state only after successful cleanup.

## Resume downloads

```python
from capo_s3 import DownloadCheckpoint

async def download_video(manager: AsyncTransferManager, state: DownloadCheckpoint) -> None:
    if "request" in state and "destination" in state:
        await manager.resume_download(state)
    else:
        await manager.download("my-bucket", "video.mp4", "copy.mp4", checkpoint=state)
```

Pass an empty dict on the first attempt. After failure, pass the same dict or its JSON round trip and keep the temporary file next to the destination. Capo replaces a regular file only after success. A resume doesn't notice damage inside the temporary file.

For `download_iter`, keep your own output and use `async for event in manager.resume_download_iter(checkpoint)`. Enter it for parallel parts, as above. Write at each offset because an incomplete part can be replayed. If S3 rejects the saved ETag, discard that transfer's partial output and start fresh.

## Transfer directories

```python
from capo_s3 import UploadRequest

def with_checksum(request: UploadRequest) -> UploadRequest:
    return {**request, "checksum_algorithm": "CRC32"}

upload_failures = await manager.upload_directory(
    "photos", "my-bucket", prefix="backup", transform=with_checksum
)
for failure in upload_failures:
    print(failure.request["source"], failure.error)

download_failures = await manager.download_directory("my-bucket", "restored", prefix="backup/")
for failure in download_failures:
    print(failure.request["key"], failure.error)
```

Both calls run up to `max_concurrency` files at once and continue past individual transfer errors. **Check both failure lists** (`FileUploadFailed` or `FileDownloadFailed`) before reporting success. Avoid logging entire requests because they can contain encryption keys.

- Both accept `prefix`, `delimiter` and a synchronous `transform` that returns an `UploadRequest` or `DownloadRequest`.
- Upload skips symlinks unless `follow_symbolic_links=True`. Use `max_depth=1` for direct children.
- Download accepts a synchronous `filter` on each listed object. Use a trailing slash to match a folder boundary. Folder markers are skipped.
- `upload_directory_iter` and `download_directory_iter` yield per-file transfers, one file after another. Enter each with `async with`, exhaust it with `async for`, and handle failures yourself. A download from `download_directory_iter` fetches one part at a time, in order, and its loop may use the client. Passing `max_concurrency` above 1 in `transfer_config_overrides` makes its parts parallel, and then the loop must not.

## Check exact arguments and errors

The manager supplies the upload body, download ranges and copy source. Use `op-doc` for shared S3 option descriptions. Check accepted names on the manager itself. From the repo root, replace `upload` with the method you need.

```sh
PYTHONPATH=services/s3/src .venv/bin/python -c 'import inspect; from capo_s3 import AsyncTransferManager as M; print(*inspect.signature(M.upload).parameters)'
```

Handle `capo_s3.errors.SourceFileChangedError` before its parent `TransferError` if recovery differs. S3, transport and filesystem errors can propagate separately.
