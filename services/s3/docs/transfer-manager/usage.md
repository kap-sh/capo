---
title: Transfer manager
description: "Upload, download and copy large files with capo-s3's transfer manager: multipart transfers, progress, directories, and resuming a failed transfer."
---

# Transfer manager

The transfer manager moves whole files and objects: it uploads a file to S3, downloads an
object into a file, and copies an object from one place in S3 to another. You give it the
file and the key, and it decides how many requests that takes.

A small file goes up in a single `put_object`. A large one becomes a
[multipart upload](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html):
the manager creates it, sends the file in parts, and completes it, or aborts it if
something goes wrong so that S3 does not keep the parts. Downloads and copies are split
into parts the same way. Several parts move at once, and so do the files of a directory. A
part is read from disk or written to it as it goes, so a large file is never held in memory.

On top of that it reports progress, transfers whole directories, and can resume a transfer
that failed halfway, even from another process.

There are two managers with the same methods: `AsyncTransferManager` wraps an
`AsyncS3Client` and works under asyncio and trio, `TransferManager` wraps an `S3Client`.
Every example has an Async and a Sync tab.

## Create a transfer manager

A transfer manager wraps a client you already have, and sends every request through it,
with its credentials, region, endpoint and retries. It does not open or close the client.
Use it as a context manager, so that what it holds is released when you are done:

=== "Async"

    ```python
    from capo_s3 import AsyncS3Client, AsyncTransferManager

    async with AsyncS3Client(region="us-east-1") as s3:
        async with AsyncTransferManager(s3) as manager:
            ...
    ```

=== "Sync"

    ```python
    from capo_s3 import S3Client, TransferManager

    with S3Client(region="us-east-1") as s3:
        with TransferManager(s3) as manager:
            ...
    ```

If a `with` block doesn't fit, call `aclose()` on `AsyncTransferManager` or `close()` on
`TransferManager` yourself. `TransferManager` keeps threads, and closing it ends them once the
running transfers are done, so leave every `download_iter` block first. `AsyncTransferManager`
has nothing to release yet. Don't use a manager after closing it.

Its settings control how transfers are split into parts and how many requests run at once.
All of them have defaults; the [API reference](api/transfer-manager.md) describes each one.

The examples below use this `manager`.

## Upload a file

`upload` takes the path of a file, the bucket and the key, and returns the output of the
last request: `put_object` for a small file, `complete_multipart_upload` for a large one.
Its other keywords are those of `put_object`, and are sent with the request that creates
the object, so the content type, metadata, tags, encryption and checksum apply to a
multipart upload too.

=== "Async"

    ```python
    output = await manager.upload(
        "video.mp4",
        "my-bucket",
        "videos/video.mp4",
        content_type="video/mp4",
        metadata={"team": "media"},
        checksum_algorithm="CRC32",
    )
    print(output["e_tag"])
    ```

=== "Sync"

    ```python
    output = manager.upload(
        "video.mp4",
        "my-bucket",
        "videos/video.mp4",
        content_type="video/mp4",
        metadata={"team": "media"},
        checksum_algorithm="CRC32",
    )
    print(output["e_tag"])
    ```

If an upload fails, the error is raised as it came from the client, and a multipart upload
is aborted first. Nothing is left in the bucket, and nothing is billed for. To be able to
pick it up later instead, see [Resume a failed transfer](#resume-a-failed-transfer).

The parts that are being sent when an upload or a copy fails run to their end before the
abort. A cancellation, such as a timeout around an `AsyncTransferManager` call, does not
wait for them, and neither does an error in `transform` or in the file walk of an async
`upload_directory`. S3 may then still receive a part after the abort, and bill for it. If you
cancel transfers, add a
[lifecycle rule](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-abort-incomplete-mpu-lifecycle-config.html)
that aborts incomplete multipart uploads after a few days.

S3 takes parts of at least 5 MiB, and at most 10,000 of them, so the manager raises
`target_part_size_bytes` where it is too small for the file. An empty file always goes up
in a single `put_object`, and a file over 5 GiB always in parts.

A file that changes while it is uploaded fails the upload with `SourceFileChangedError`
rather than leaving an object made of two versions of it. It is a `TransferError`, like every
failure the transfer manager raises itself; both are in `capo_s3.errors`.

## Download an object

`download` takes the bucket, the key and the path to write to. Its other keywords are
those of `get_object`, such as `version_id`, `if_match` or the SSE-C key.

=== "Async"

    ```python
    await manager.download("my-bucket", "videos/video.mp4", "video.mp4")
    ```

=== "Sync"

    ```python
    manager.download("my-bucket", "videos/video.mp4", "video.mp4")
    ```

Every request after the first is pinned to the ETag of the first response. If the object
is replaced while it downloads, S3 refuses the next part with `PreconditionFailed` and the
download fails, rather than writing a file made of two versions.

The bytes are written to a hidden file next to the destination, which replaces it once
the whole object has arrived. A download that fails leaves the destination as it was,
whether it existed or not, and deletes the hidden file, unless you download with a
checkpoint to finish it later. A destination such as `/dev/stdout` or `/dev/fd/3` is
written to directly.

## Copy an object

`copy` copies an object inside S3, from a source bucket and key to a bucket and key. The
bytes never pass through your machine: S3 copies them itself. Its other keywords are those
of `copy_object`.

=== "Async"

    ```python
    await manager.copy("my-bucket", "videos/video.mp4", "archive-bucket", "2026/video.mp4")
    ```

=== "Sync"

    ```python
    manager.copy("my-bucket", "videos/video.mp4", "archive-bucket", "2026/video.mp4")
    ```

`copy_object` alone stops at 5 GiB. The manager copies an object of
`multipart_upload_threshold_bytes` or more, and any object over 5 GiB, in parts with
`upload_part_copy`, raising the part size if that is what it takes to stay within 10,000
parts. An object that fits in one part is always copied with a single `copy_object`.

A copy keeps the source's content type, metadata and other headers unless you pass
`metadata_directive="REPLACE"` with new ones, and its tags unless you pass
`tagging_directive="REPLACE"` with new ones, whether it is copied in one request or in
parts. Annotations are not copied.

=== "Async"

    ```python
    await manager.copy(
        "my-bucket",
        "videos/video.mp4",
        "archive-bucket",
        "2026/video.mp4",
        tagging_directive="REPLACE",
        tagging="team=media",
    )
    ```

=== "Sync"

    ```python
    manager.copy(
        "my-bucket",
        "videos/video.mp4",
        "archive-bucket",
        "2026/video.mp4",
        tagging_directive="REPLACE",
        tagging="team=media",
    )
    ```

## Limit the requests in flight

`max_concurrency` is how many S3 requests the manager has in flight at once, over all its
transfers. The default is 10, and less than 1 counts as 1. Use one manager for all your
transfers, and they share that limit.

=== "Async"

    ```python
    manager = AsyncTransferManager(s3, max_concurrency=4)
    ```

=== "Sync"

    ```python
    manager = TransferManager(s3, max_concurrency=4)
    ```

With 1, a transfer moves one part at a time, in order. An upload reads a part only when it
may send it, so parts take at most `max_concurrency` times the part size in memory.

A client opens at most 10 connections to a host by default, and a request waits until one is
free. So for one bucket, a `max_concurrency` above 10 does nothing on its own: no more
requests run at once, and the uploads that wait still hold their part in memory. To go higher,
give the client an HTTP handler that allows a few more connections than `max_concurrency`:

=== "Async"

    ```python
    from zapros import AsyncStdNetworkHandler

    handler = AsyncStdNetworkHandler(
        http1={
            "max_connections_per_host": 36,
            # How many stay open for reuse, 10 by default
            "max_idle_connections_per_host": 36,
        }
    )
    async with AsyncS3Client(region="us-east-1", http_handler=handler) as s3:
        async with AsyncTransferManager(s3, max_concurrency=32) as manager:
            ...
    ```

=== "Sync"

    ```python
    from zapros import StdNetworkHandler

    handler = StdNetworkHandler(
        http1={
            "max_connections_per_host": 36,
            # How many stay open for reuse, 10 by default
            "max_idle_connections_per_host": 36,
        }
    )
    with S3Client(region="us-east-1", http_handler=handler) as s3:
        with TransferManager(s3, max_concurrency=32) as manager:
            ...
    ```

Three kinds of requests come on top of the limit: the abort that cleans up after a failed
transfer, a [`download_iter`](#download-in-chunks) that is only iterated, and the listing of
`download_directory`.

By default an object is downloaded in the parts it was uploaded in, so one that was uploaded
in a single request comes back in a single request. Some S3-compatible stores, such as
RustFS, don't say how many parts an object has, and then its parts are downloaded one at a
time. With `multipart_download_type="range"` the manager asks for byte ranges instead, which
run in parallel in both cases.

When one part fails, the others are stopped. In an upload or a copy the parts in flight run to
their end first, and the error arrives after that. The parts of a download stop at once with
`AsyncTransferManager`. `TransferManager` can't interrupt a request that is already running, so
there the error arrives once they are done.

## Change the settings for one transfer

The transfer methods take `transfer_config_overrides`, which replaces the manager's
settings for that call only, and `config_overrides`, which does the same for the client's
settings, such as retries. `max_concurrency` works differently there: it caps how many of
the manager's requests the call may use, and can't raise the manager's limit. For a directory
it caps each file. A resume takes no `transfer_config_overrides`: it keeps the settings its
parts were counted in.

=== "Async"

    ```python
    # bigger parts for one large file
    await manager.upload(
        "backup.tar",
        "my-bucket",
        "backup.tar",
        transfer_config_overrides={"target_part_size_bytes": 64 * 1024 * 1024},
    )

    # byte ranges for one download
    await manager.download(
        "my-bucket",
        "backup.tar",
        "backup.tar",
        transfer_config_overrides={"multipart_download_type": "range"},
    )
    ```

=== "Sync"

    ```python
    # bigger parts for one large file
    manager.upload(
        "backup.tar",
        "my-bucket",
        "backup.tar",
        transfer_config_overrides={"target_part_size_bytes": 64 * 1024 * 1024},
    )

    # byte ranges for one download
    manager.download(
        "my-bucket",
        "backup.tar",
        "backup.tar",
        transfer_config_overrides={"multipart_download_type": "range"},
    )
    ```

## Track progress

`upload`, `download` and `copy` return once the transfer is done. Their `_iter` variants
let you watch it instead.

`upload_iter` and `copy_iter` return a transfer to use as a context manager. Entering it
starts the transfer, iterating it sends the bytes and yields a `Transferred` event after
each part (one event for a transfer done in a single request), in the order the parts finish.
Leaving the block completes it. Once the block is left, `output` holds what
`upload` would have returned.

=== "Async"

    ```python
    async with manager.upload_iter("video.mp4", "my-bucket", "videos/video.mp4") as upload:
        async for event in upload:
            print(f"{event.transferred_bytes} of {event.total_bytes} bytes sent")
    print(upload.output)
    ```

=== "Sync"

    ```python
    with manager.upload_iter("video.mp4", "my-bucket", "videos/video.mp4") as upload:
        for event in upload:
            print(f"{event.transferred_bytes} of {event.total_bytes} bytes sent")
    print(upload.output)
    ```

Leaving the block early, with `break` or an error, aborts the multipart upload, the same as
a failed `upload`, unless the transfer has a [checkpoint](#resume-a-failed-transfer).

### Download in chunks

`download_iter` does not write a file. It yields a `Downloaded` event for every chunk that
arrives, with the bytes and their offset in the object, and you put them where you want:
into memory, another file, or a stream.

=== "Async"

    ```python
    data = bytearray()
    async for event in manager.download_iter("my-bucket", "videos/video.mp4"):
        data[event.offset : event.offset + len(event.data)] = event.data
        print(f"{event.transferred_bytes} of {event.total_bytes} bytes received")
    ```

=== "Sync"

    ```python
    data = bytearray()
    for event in manager.download_iter("my-bucket", "videos/video.mp4"):
        data[event.offset : event.offset + len(event.data)] = event.data
        print(f"{event.transferred_bytes} of {event.total_bytes} bytes received")
    ```

Iterated like this, it fetches one part at a time and gives the chunks in order. If you stop
before the last event, close the iterator, with `contextlib.aclosing` or
`contextlib.closing`, so that the response it is reading is closed too.

To fetch the parts in parallel, enter it. **The chunks then come in any order**, so put each
one at its `event.offset`:

=== "Async"

    ```python
    with open("video.mp4", "wb") as f:
        async with manager.download_iter("my-bucket", "videos/video.mp4") as events:
            async for event in events:
                f.seek(event.offset)
                f.write(event.data)
    ```

=== "Sync"

    ```python
    with open("video.mp4", "wb") as f:
        with manager.download_iter("my-bucket", "videos/video.mp4") as events:
            for event in events:
                f.seek(event.offset)
                f.write(event.data)
    ```

Always leave the block. `TransferManager` uses threads, and Python waits for them when the
program ends: if you enter the download inside a generator of your own, close that generator,
or the program may never exit.

Leaving the block stops the parts that are still running, so it needs no `aclosing`.

!!! warning "Don't use the same client inside the block's loop"
    The parts may hold every connection of the client while they wait for the loop to take
    their next chunk. A request the loop makes with the same client, through this manager,
    another one or none, could then wait forever. Use another client there, or do that work
    after the block. A slow loop can make everything else that uses the client wait too.
    Without entering it, the loop may use the client.

If one step raises, for example because you put a timeout around it, the download is over: the
next step raises `TransferError`. With a [checkpoint](#resume-a-failed-transfer) you can resume
it.

## Upload and download a directory

`upload_directory` uploads every file under a directory. A file's key is its path below the
directory, after `prefix`: with `prefix="backup"`, `photos/2026/cat.jpg` goes up as
`backup/2026/cat.jpg`.

=== "Async"

    ```python
    failed = await manager.upload_directory("photos", "my-bucket", prefix="backup")
    for failure in failed:
        print(f"{failure.request['source']} failed: {failure.error}")
    ```

=== "Sync"

    ```python
    failed = manager.upload_directory("photos", "my-bucket", prefix="backup")
    for failure in failed:
        print(f"{failure.request['source']} failed: {failure.error}")
    ```

Up to `max_concurrency` files are transferred at once, and they share the manager's limit with
their parts. A file that fails does not stop the others. It comes back in the returned list,
with the arguments it was uploaded with and the error, and an empty list means every file
made it.

With a `delimiter` other than `/`, two files can end up with the same key: with
`delimiter="-"`, both `a/b` and `a-b` go up as `a-b`. A `transform` can do that too. Only the
first is uploaded, and the others come back as failed.

`download_directory` does the reverse: every object under `prefix` is written below the
destination, at its key after the prefix. A key ending in `/` is the marker of a folder and
is skipped. A key that would land outside the destination, such as one with `../` in it
or one that leads through a symbolic link, fails instead of writing there, and a download
that fails leaves no file behind. Two keys can lead to the same file, such as `a/b` and
`a//b`: the one that finishes last wins.

=== "Async"

    ```python
    await manager.download_directory("my-bucket", "restored", prefix="backup/")
    ```

=== "Sync"

    ```python
    manager.download_directory("my-bucket", "restored", prefix="backup/")
    ```

Both take `transform`, which changes the arguments of each transfer. The arguments are
those of `upload` or `download`. `download_directory` also takes `filter`, which picks the
objects.

=== "Async"

    ```python
    from capo_s3 import UploadRequest


    def with_checksum(request: UploadRequest) -> UploadRequest:
        return {**request, "checksum_algorithm": "CRC32"}


    await manager.upload_directory(
        "photos",
        "my-bucket",
        transform=with_checksum,
    )
    ```

=== "Sync"

    ```python
    from capo_s3 import UploadRequest


    def with_checksum(request: UploadRequest) -> UploadRequest:
        return {**request, "checksum_algorithm": "CRC32"}


    manager.upload_directory(
        "photos",
        "my-bucket",
        transform=with_checksum,
    )
    ```

Their `_iter` variants hand out one transfer per file, to run like one from `upload_iter`.
Here an error is yours to handle: it is raised, not collected.

=== "Async"

    ```python
    async for upload in manager.upload_directory_iter("photos", "my-bucket"):
        async with upload:
            async for event in upload:
                print(upload.request["key"], event.transferred_bytes, event.total_bytes)
    ```

=== "Sync"

    ```python
    for upload in manager.upload_directory_iter("photos", "my-bucket"):
        with upload:
            for event in upload:
                print(upload.request["key"], event.transferred_bytes, event.total_bytes)
    ```

They hand out one file after the other, and the parts of an upload you entered run in parallel.
A download from `download_directory_iter` writes its file itself. It fetches one part at a time,
in order, and the loop over its events may use the client. That part counts towards the
manager's limit, so with a manager whose `max_concurrency` is 1, call only the client there. If
you set a `max_concurrency` above 1 in `transfer_config_overrides`, the parts run in parallel, and
the loop must not use the same client, as with an entered `download_iter`.

## Resume a failed transfer

A large transfer that fails halfway, from a dropped connection, a crash or a deploy, does
not have to start over. Pass an empty checkpoint as `checkpoint` to `upload`, `upload_iter`,
`download` or `download_iter`. The transfer records its arguments in it before the first
request, then each part as it is done.

=== "Async"

    ```python
    import json

    from capo_s3 import UploadCheckpoint

    checkpoint: UploadCheckpoint = {}
    try:
        await manager.upload("video.mp4", "my-bucket", "videos/video.mp4", checkpoint=checkpoint)
    except Exception:
        with open("upload.json", "w") as f:
            json.dump(checkpoint, f)
        raise
    ```

=== "Sync"

    ```python
    import json

    from capo_s3 import UploadCheckpoint

    checkpoint: UploadCheckpoint = {}
    try:
        manager.upload("video.mp4", "my-bucket", "videos/video.mp4", checkpoint=checkpoint)
    except Exception:
        with open("upload.json", "w") as f:
            json.dump(checkpoint, f)
        raise
    ```

The checkpoint holds plain values, so it can be saved as JSON and resumed by another
process. `resume_upload` needs nothing else: it reads the file, bucket, key and arguments
from the checkpoint, and sends only the parts S3 does not have yet. It asks S3 which ones
it has, so a checkpoint you saved some time before a crash works too. If S3 can't tell, for
example because `s3:ListMultipartUploadParts` is not allowed, it goes by the parts in the checkpoint.

=== "Async"

    ```python
    with open("upload.json") as f:
        checkpoint = json.load(f)
    await manager.resume_upload(checkpoint)
    ```

=== "Sync"

    ```python
    with open("upload.json") as f:
        checkpoint = json.load(f)
    manager.resume_upload(checkpoint)
    ```

A resume records into the checkpoint too, so if it fails, save the checkpoint again and
resume once more. The checkpoint is emptied once the transfer completes.

!!! warning "A kept upload is billed"
    With a checkpoint, an upload that fails or is left early keeps its multipart upload
    open, since that is what a resume continues. S3 keeps, and bills for, its parts until
    `resume_upload` completes it or you abort it yourself:

    === "Async"

        ```python
        request = checkpoint["request"]
        await s3.abort_multipart_upload(request["bucket"], request["key"], upload_id=checkpoint["upload_id"])
        ```

    === "Sync"

        ```python
        request = checkpoint["request"]
        s3.abort_multipart_upload(request["bucket"], request["key"], upload_id=checkpoint["upload_id"])
        ```

    A process that crashes never gets to either, so add a
    [lifecycle rule](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpu-abort-incomplete-mpu-lifecycle-config.html)
    that aborts incomplete multipart uploads after a few days.

A download resumes the same way. With a checkpoint, a download that fails keeps the
hidden file with the parts that arrived. `resume_download` fetches only the missing parts and
moves the file into place. A checkpoint from `download_iter` has no file, so resume it with
`resume_download_iter`. It yields the missing parts as `download_iter` would: in order when you
iterate it, in parallel and in any order when you enter it.

=== "Async"

    ```python
    from capo_s3 import DownloadCheckpoint

    checkpoint: DownloadCheckpoint = {}
    try:
        await manager.download("my-bucket", "videos/video.mp4", "video.mp4", checkpoint=checkpoint)
    except Exception:
        await manager.resume_download(checkpoint)
    ```

=== "Sync"

    ```python
    from capo_s3 import DownloadCheckpoint

    checkpoint: DownloadCheckpoint = {}
    try:
        manager.download("my-bucket", "videos/video.mp4", "video.mp4", checkpoint=checkpoint)
    except Exception:
        manager.resume_download(checkpoint)
    ```

A resume trusts the hidden file. It checks only that it is still the same file and not too
short for the parts in the checkpoint, and starts the download over otherwise. Damage inside
the file, for example after a power loss, is not noticed. If you suspect it, delete
the file and start over with an empty checkpoint.

To give a download up instead, delete the hidden file, which the checkpoint names as
`temporary_file`. Do that too before you start over with an empty checkpoint, such as when the
object changed and S3 refuses the resume with `PreconditionFailed`.

=== "Async"

    ```python
    import os

    if "temporary_file" in checkpoint:
        os.remove(checkpoint["temporary_file"])
    ```

=== "Sync"

    ```python
    import os

    if "temporary_file" in checkpoint:
        os.remove(checkpoint["temporary_file"])
    ```

Otherwise treat a checkpoint as opaque: save it, load it and pass it back. These are the only
fields meant to be read. The others are how a resume works, and can change in any release.

- `request`: the arguments the transfer was started with, such as `bucket` and `key`.
- `upload_id`: the ID of the multipart upload, once S3 has created it.
- `destination` and `temporary_file`: where a file download goes, and the hidden file next to it.
