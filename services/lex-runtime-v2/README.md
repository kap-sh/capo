# capo-lex-runtime-v2: typed, async Python SDK for AWS Lex Runtime V2

`capo-lex-runtime-v2` is a typed Python SDK for AWS Lex Runtime V2. It has an async client, `AsyncLexRuntimeV2Client`, for asyncio and trio, and a sync client, `LexRuntimeV2Client`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/lex-runtime-v2/](https://capo-sdk.dev/services/lex-runtime-v2/)

## Installation

```
pip install capo-lex-runtime-v2
```

## Usage

```python
from capo_lex_runtime_v2 import AsyncLexRuntimeV2Client


async def main():
    async with AsyncLexRuntimeV2Client() as lex_runtime_v2:
        # Example: call the delete_session operation
        response = await lex_runtime_v2.delete_session()
        print(response["bot_id"])
```

## Streaming Request

Some operations accept a streaming request body. Pass an async iterator of `bytes` chunks, or the whole body as `bytes`, for the streaming parameter.

A plain iterator can be sent only once, so if a request fails after its body was transmitted the operation is not retried. To get retries for streamed uploads, pass a `Body` instead: it wraps a source that can be reopened, and every attempt streams a fresh copy. `Body.from_path` (sync client) and `Body.async_from_path` (async client, needs `anyio`) stream a file from disk; `Body(opener)` takes any context manager that yields a `(stream, length)` pair.

```python
from capo_lex_runtime_v2 import AsyncLexRuntimeV2Client, Body


async def main():
    async with AsyncLexRuntimeV2Client() as lex_runtime_v2:
        # Example: call recognize_utterance with a streaming request body
        async def chunks():
            yield b'Hello, World!'

        response = await lex_runtime_v2.recognize_utterance(input_stream=chunks())
        print(response)

        # Or pass the whole body as bytes
        response = await lex_runtime_v2.recognize_utterance(input_stream=b'Hello, World!')
        print(response)

        # Or stream a file with Body: the file is reopened on every retry
        # and Content-Length is taken from its size, so no content_length needed
        response = await lex_runtime_v2.recognize_utterance(input_stream=Body.async_from_path("hello.txt"))
        print(response)
```

## Streaming Response

Some operations return a streaming response body. Use the operation as an async context manager and iterate over the response field to read chunks.

```python
from capo_lex_runtime_v2 import AsyncLexRuntimeV2Client


async def main():
    async with AsyncLexRuntimeV2Client() as lex_runtime_v2:
        # Example: call put_session and read the streaming response
        async with lex_runtime_v2.put_session() as response:
            async for chunk in response["audio_stream"]:
                print(chunk)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_lex_runtime_v2 import AsyncLexRuntimeV2Client
from capo_lex_runtime_v2.errors import AccessDeniedException


async def main():
    async with AsyncLexRuntimeV2Client() as lex_runtime_v2:
        try:
            await lex_runtime_v2.delete_session()
        except AccessDeniedException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_lex_runtime_v2 import AsyncLexRuntimeV2Client


async def main():
    async with AsyncLexRuntimeV2Client() as lex_runtime_v2:
        # Default: 3 attempts for every operation
        response = await lex_runtime_v2.delete_session()

        # Override per operation
        response = await lex_runtime_v2.delete_session(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await lex_runtime_v2.delete_session(config_overrides={"retry_max_attempts": 1})
```
