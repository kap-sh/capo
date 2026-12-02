# capo-elb-proxy: typed, async Python SDK for AWS Elb Proxy

`capo-elb-proxy` is a typed Python SDK for AWS Elb Proxy. It has an async client, `AsyncELBProxyClient`, for asyncio and trio, and a sync client, `ELBProxyClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/elb-proxy/](https://capo-sdk.dev/services/elb-proxy/)

## Installation

```
pip install capo-elb-proxy
```

## Usage

```python
from capo_elb_proxy import AsyncELBProxyClient


async def main():
    async with AsyncELBProxyClient() as elb_proxy:
        # Example: call the list_proxy_versions operation
        response = await elb_proxy.list_proxy_versions()
        print(response["items"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_elb_proxy import AsyncELBProxyClient


async def main():
    async with AsyncELBProxyClient() as elb_proxy:
        # Example: paginate over list_proxy_versions
        async for item in elb_proxy.iter_list_proxy_versions():
            print(item)
```

## Waiters

Waiters poll an operation until a resource reaches a desired state. If the operation supports waiters it will have a `wait_until_` prefixed method.

```python
from capo_elb_proxy import AsyncELBProxyClient


async def main():
    async with AsyncELBProxyClient() as elb_proxy:
        # Example: wait for proxy_deleted
        await elb_proxy.wait_until_proxy_deleted(max_wait_time=300)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_elb_proxy import AsyncELBProxyClient
from capo_elb_proxy.error import InternalServerException


async def main():
    async with AsyncELBProxyClient() as elb_proxy:
        try:
            await elb_proxy.list_proxy_versions()
        except InternalServerException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_elb_proxy import AsyncELBProxyClient


async def main():
    async with AsyncELBProxyClient() as elb_proxy:
        # Default: 3 attempts for every operation
        response = await elb_proxy.list_proxy_versions()

        # Override per operation
        response = await elb_proxy.list_proxy_versions(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await elb_proxy.list_proxy_versions(config_overrides={"retry_max_attempts": 1})
```
