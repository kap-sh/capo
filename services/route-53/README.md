# capo-route-53: typed, async Python SDK for AWS Route 53

`capo-route-53` is a typed Python SDK for AWS Route 53. It has an async client, `AsyncRoute53Client`, for asyncio and trio, and a sync client, `Route53Client`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/route-53/](https://capo-sdk.dev/services/route-53/)

## Installation

```
pip install capo-route-53
```

## Usage

```python
from capo_route_53 import AsyncRoute53Client


async def main():
    async with AsyncRoute53Client() as route53:
        # Example: call the activate_key_signing_key operation
        response = await route53.activate_key_signing_key()
        print(response["change_info"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_route_53 import AsyncRoute53Client


async def main():
    async with AsyncRoute53Client() as route53:
        # Example: paginate over list_cidr_blocks
        async for item in route53.iter_list_cidr_blocks():
            print(item)
```

## Waiters

Waiters poll an operation until a resource reaches a desired state. If the operation supports waiters it will have a `wait_until_` prefixed method.

```python
from capo_route_53 import AsyncRoute53Client


async def main():
    async with AsyncRoute53Client() as route53:
        # Example: wait for resource_record_sets_changed
        await route53.wait_until_resource_record_sets_changed(max_wait_time=300)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_route_53 import AsyncRoute53Client
from capo_route_53.errors import ConcurrentModification


async def main():
    async with AsyncRoute53Client() as route53:
        try:
            await route53.activate_key_signing_key()
        except ConcurrentModification as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_route_53 import AsyncRoute53Client


async def main():
    async with AsyncRoute53Client() as route53:
        # Default: 3 attempts for every operation
        response = await route53.activate_key_signing_key()

        # Override per operation
        response = await route53.activate_key_signing_key(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await route53.activate_key_signing_key(config_overrides={"retry_max_attempts": 1})
```
