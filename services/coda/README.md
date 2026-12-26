# capo-coda: typed, async Python SDK for AWS Coda

`capo-coda` is a typed Python SDK for AWS Coda. It has an async client, `AsyncCODAClient`, for asyncio and trio, and a sync client, `CODAClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/coda/](https://capo-sdk.dev/services/coda/)

## Installation

```
pip install capo-coda
```

## Usage

```python
from capo_coda import AsyncCODAClient


async def main():
    async with AsyncCODAClient() as coda:
        # Example: call the accept_delegation operation
        response = await coda.accept_delegation()
        print(response["delegation"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_coda import AsyncCODAClient


async def main():
    async with AsyncCODAClient() as coda:
        # Example: paginate over list_access_groups
        async for item in coda.iter_list_access_groups():
            print(item)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_coda import AsyncCODAClient
from capo_coda.errors import AccessDeniedException


async def main():
    async with AsyncCODAClient() as coda:
        try:
            await coda.accept_delegation()
        except AccessDeniedException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_coda import AsyncCODAClient


async def main():
    async with AsyncCODAClient() as coda:
        # Default: 3 attempts for every operation
        response = await coda.accept_delegation()

        # Override per operation
        response = await coda.accept_delegation(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await coda.accept_delegation(config_overrides={"retry_max_attempts": 1})
```
