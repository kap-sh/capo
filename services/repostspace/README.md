# capo-repostspace: typed, async Python SDK for AWS Repostspace

`capo-repostspace` is a typed Python SDK for AWS Repostspace. It has an async client, `AsyncrepostspaceClient`, for asyncio and trio, and a sync client, `repostspaceClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/repostspace/](https://capo-sdk.dev/services/repostspace/)

## Installation

```
pip install capo-repostspace
```

## Usage

```python
from capo_repostspace import AsyncrepostspaceClient


async def main():
    async with AsyncrepostspaceClient() as repostspace:
        # Example: call the batch_add_channel_role_to_accessors operation
        response = await repostspace.batch_add_channel_role_to_accessors()
        print(response["added_accessor_ids"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_repostspace import AsyncrepostspaceClient


async def main():
    async with AsyncrepostspaceClient() as repostspace:
        # Example: paginate over list_channels
        async for item in repostspace.iter_list_channels():
            print(item)
```

## Waiters

Waiters poll an operation until a resource reaches a desired state. If the operation supports waiters it will have a `wait_until_` prefixed method.

```python
from capo_repostspace import AsyncrepostspaceClient


async def main():
    async with AsyncrepostspaceClient() as repostspace:
        # Example: wait for channel_created
        await repostspace.wait_until_channel_created(max_wait_time=300)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_repostspace import AsyncrepostspaceClient
from capo_repostspace.errors import AccessDeniedException


async def main():
    async with AsyncrepostspaceClient() as repostspace:
        try:
            await repostspace.batch_add_channel_role_to_accessors()
        except AccessDeniedException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_repostspace import AsyncrepostspaceClient


async def main():
    async with AsyncrepostspaceClient() as repostspace:
        # Default: 3 attempts for every operation
        response = await repostspace.batch_add_channel_role_to_accessors()

        # Override per operation
        response = await repostspace.batch_add_channel_role_to_accessors(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await repostspace.batch_add_channel_role_to_accessors(config_overrides={"retry_max_attempts": 1})
```
