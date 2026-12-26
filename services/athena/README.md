# capo-athena: typed, async Python SDK for AWS Athena

`capo-athena` is a typed Python SDK for AWS Athena. It has an async client, `AsyncAthenaClient`, for asyncio and trio, and a sync client, `AthenaClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/athena/](https://capo-sdk.dev/services/athena/)

## Installation

```
pip install capo-athena
```

## Usage

```python
from capo_athena import AsyncAthenaClient


async def main():
    async with AsyncAthenaClient() as athena:
        # Example: call the batch_get_named_query operation
        response = await athena.batch_get_named_query()
        print(response["named_queries"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_athena import AsyncAthenaClient


async def main():
    async with AsyncAthenaClient() as athena:
        # Example: paginate over get_query_results
        async for item in athena.iter_get_query_results():
            print(item)
```

## Streaming Response

Some operations return a streaming response body. Use the operation as an async context manager and iterate over the response field to read chunks.

```python
from capo_athena import AsyncAthenaClient


async def main():
    async with AsyncAthenaClient() as athena:
        # Example: call get_query_result_stream and read the streaming response
        async with athena.get_query_result_stream() as response:
            async for chunk in response["body"]:
                print(chunk)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_athena import AsyncAthenaClient
from capo_athena.errors import InternalServerException


async def main():
    async with AsyncAthenaClient() as athena:
        try:
            await athena.batch_get_named_query()
        except InternalServerException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_athena import AsyncAthenaClient


async def main():
    async with AsyncAthenaClient() as athena:
        # Default: 3 attempts for every operation
        response = await athena.batch_get_named_query()

        # Override per operation
        response = await athena.batch_get_named_query(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await athena.batch_get_named_query(config_overrides={"retry_max_attempts": 1})
```
