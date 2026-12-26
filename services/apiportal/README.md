# capo-apiportal: typed, async Python SDK for AWS Apiportal

`capo-apiportal` is a typed Python SDK for AWS Apiportal. It has an async client, `AsyncAPIPortalClient`, for asyncio and trio, and a sync client, `APIPortalClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/apiportal/](https://capo-sdk.dev/services/apiportal/)

## Installation

```
pip install capo-apiportal
```

## Usage

```python
from capo_apiportal import AsyncAPIPortalClient


async def main():
    async with AsyncAPIPortalClient() as api_portal:
        # Example: call the get_api_inventory_item operation
        response = await api_portal.get_api_inventory_item()
        print(response["item"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_apiportal import AsyncAPIPortalClient


async def main():
    async with AsyncAPIPortalClient() as api_portal:
        # Example: paginate over list_api_inventory_items
        async for item in api_portal.iter_list_api_inventory_items():
            print(item)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_apiportal import AsyncAPIPortalClient
from capo_apiportal.errors import AccessDeniedException


async def main():
    async with AsyncAPIPortalClient() as api_portal:
        try:
            await api_portal.get_api_inventory_item()
        except AccessDeniedException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_apiportal import AsyncAPIPortalClient


async def main():
    async with AsyncAPIPortalClient() as api_portal:
        # Default: 3 attempts for every operation
        response = await api_portal.get_api_inventory_item()

        # Override per operation
        response = await api_portal.get_api_inventory_item(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await api_portal.get_api_inventory_item(config_overrides={"retry_max_attempts": 1})
```
