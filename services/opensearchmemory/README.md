# capo-opensearchmemory: typed, async Python SDK for AWS Opensearchmemory

`capo-opensearchmemory` is a typed Python SDK for AWS Opensearchmemory. It has an async client, `AsyncOpenSearchMemoryClient`, for asyncio and trio, and a sync client, `OpenSearchMemoryClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/opensearchmemory/](https://capo-sdk.dev/services/opensearchmemory/)

## Installation

```
pip install capo-opensearchmemory
```

## Usage

```python
from capo_opensearchmemory import AsyncOpenSearchMemoryClient


async def main():
    async with AsyncOpenSearchMemoryClient() as open_search_memory:
        # Example: call the list_tags_for_resource operation
        response = await open_search_memory.list_tags_for_resource()
        print(response["tags"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_opensearchmemory import AsyncOpenSearchMemoryClient


async def main():
    async with AsyncOpenSearchMemoryClient() as open_search_memory:
        # Example: paginate over list_spaces
        async for item in open_search_memory.iter_list_spaces():
            print(item)
```

## Waiters

Waiters poll an operation until a resource reaches a desired state. If the operation supports waiters it will have a `wait_until_` prefixed method.

```python
from capo_opensearchmemory import AsyncOpenSearchMemoryClient


async def main():
    async with AsyncOpenSearchMemoryClient() as open_search_memory:
        # Example: wait for space_active
        await open_search_memory.wait_until_space_active(max_wait_time=300)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_opensearchmemory import AsyncOpenSearchMemoryClient
from capo_opensearchmemory.errors import AccessDeniedException


async def main():
    async with AsyncOpenSearchMemoryClient() as open_search_memory:
        try:
            await open_search_memory.list_tags_for_resource()
        except AccessDeniedException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_opensearchmemory import AsyncOpenSearchMemoryClient


async def main():
    async with AsyncOpenSearchMemoryClient() as open_search_memory:
        # Default: 3 attempts for every operation
        response = await open_search_memory.list_tags_for_resource()

        # Override per operation
        response = await open_search_memory.list_tags_for_resource(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await open_search_memory.list_tags_for_resource(config_overrides={"retry_max_attempts": 1})
```
