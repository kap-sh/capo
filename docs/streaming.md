---
description: "Send and receive bodies without loading them into memory, and read and write event streams."
---

Some operations send or receive a blob of data, such as the object body in S3 `put_object` and `get_object`. Others send or receive a stream of events. Both are streamed, so they are never held in memory all at once unless you choose to.

## Uploading bytes

A streaming input takes `bytes`:

```python
from capo_s3 import AsyncS3Client

s3_client = AsyncS3Client()

response = await s3_client.put_object("bucket_name", "key", body=b"some binary data")
```

## Uploading from an iterator

To send data without loading it all into memory, pass an iterator of `bytes`: an `AsyncIterator[bytes]` to an `Async*` client, an `Iterator[bytes]` to a sync one. The chunks can come from anywhere, such as a database or the response of another HTTP call. S3 needs the total size up front, so pass `content_length` too:

```python
from capo_s3 import AsyncS3Client

async def async_iterator():
    yield b"capo"

response = await s3_client.put_object("bucket_name", "key", body=async_iterator(), content_length=4)
```

A plain iterator can be read only once. If the request fails after the body was sent (a throttling error, a dropped connection), there is nothing left to resend, so the call is not retried. For retries, pass a `Body`.

## Retryable uploads

A `Body` wraps a source that can be reopened, and every attempt streams a fresh copy.

### From a file

`Body.from_path` (sync clients) and `Body.async_from_path` (async clients) stream a file from disk and take `content_length` from the file size, so you don't need to pass it:

```python
from capo_s3 import AsyncS3Client, Body

s3_client = AsyncS3Client()

response = await s3_client.put_object("bucket_name", "key", body=Body.async_from_path("data.bin"))
```

### From any source

For other sources, build a `Body` from an *opener*: a context manager that yields a `(stream, length)` pair each time it is entered. The SDK enters it before every attempt and exits it when the operation finishes:

```python
from contextlib import asynccontextmanager

from capo_s3 import AsyncS3Client, Body

@asynccontextmanager
async def open_rows():
    rows = await db.fetch_all()  # re-read from your data source on every attempt

    async def chunks():
        for row in rows:
            yield row

    yield chunks(), sum(len(row) for row in rows)

response = await s3_client.put_object("bucket_name", "key", body=Body(open_rows))
```

## Downloading

An operation with a streaming output returns a context manager. Read the body inside the `async with` block; the connection is released when the block ends:

```python
from capo_s3 import AsyncS3Client

s3_client = AsyncS3Client()

async with s3_client.get_object("bucket_name", "key") as response:
    async for chunk in response["body"]:
        print(chunk)
```

## Event streams

An event-stream output yields events instead of bytes. Each event is a dict with one key, the event's name, like a union:

```python
from capo_s3 import AsyncS3Client

s3_client = AsyncS3Client()


async def main():
    async with s3_client.select_object_content(
        "bucket_name",
        "key",
        expression="SELECT * FROM S3Object s WHERE s._1 > 100",
        expression_type="SQL",
        input_serialization={
            "csv": {"file_header_info": "NONE"},
            "compression_type": "NONE",
        },
        output_serialization={"csv": {}},
    ) as response:
        async for event in response["payload"]:
            if "Records" in event:
                print(event["Records"]["payload"])
            elif "End" in event:
                print("done")
```

An event newer than your client comes back as `$unknown`, see [Forward Compatibility](forward-compatibility.md#event-stream-events).

## Bidirectional event streams

Some operations stream events both ways at once, such as Bedrock Runtime `invoke_model_with_bidirectional_stream` (Nova Sonic) and Transcribe Streaming `start_stream_transcription`. Pass the input events as an async iterator. Output events arrive while it is still sending, so what you send next can depend on what came back:

```python
from capo_bedrock_runtime import AsyncBedrockRuntimeClient


async def input_events():
    yield {"chunk": {"bytes": b'{"event": {"sessionStart": {...}}}'}}
    ...  # the rest of the conversation, in Nova Sonic's JSON events


async with AsyncBedrockRuntimeClient(region="us-east-1") as bedrock:
    async with bedrock.invoke_model_with_bidirectional_stream("amazon.nova-sonic-v1:0", body=input_events()) as response:
        async for event in response["body"]:
            if "chunk" in event:
                print(event["chunk"]["bytes"])
```

These operations need HTTP/2, and the client switches to it for them on its own: there is nothing to install or configure. Other calls stay on HTTP/1.1.
