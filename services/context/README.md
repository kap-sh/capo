# capo-context: typed, async Python SDK for AWS Context

`capo-context` is a typed Python SDK for AWS Context. It has an async client, `AsyncContextClient`, for asyncio and trio, and a sync client, `ContextClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/context/](https://capo-sdk.dev/services/context/)

## Installation

```
pip install capo-context
```

## Usage

```python
from capo_context import AsyncContextClient


async def main():
    async with AsyncContextClient() as context:
        # Example: call the accept_curation_proposal operation
        response = await context.accept_curation_proposal()
        print(response["change_set_id"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_context import AsyncContextClient


async def main():
    async with AsyncContextClient() as context:
        # Example: paginate over list_agent_contexts
        async for item in context.iter_list_agent_contexts():
            print(item)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_context import AsyncContextClient
from capo_context.errors import AccessDeniedException


async def main():
    async with AsyncContextClient() as context:
        try:
            await context.accept_curation_proposal()
        except AccessDeniedException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_context import AsyncContextClient


async def main():
    async with AsyncContextClient() as context:
        # Default: 3 attempts for every operation
        response = await context.accept_curation_proposal()

        # Override per operation
        response = await context.accept_curation_proposal(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await context.accept_curation_proposal(config_overrides={"retry_max_attempts": 1})
```
