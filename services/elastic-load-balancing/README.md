# capo-elastic-load-balancing: typed, async Python SDK for AWS Elastic Load Balancing

`capo-elastic-load-balancing` is a typed Python SDK for AWS Elastic Load Balancing. It has an async client, `AsyncElasticLoadBalancingClient`, for asyncio and trio, and a sync client, `ElasticLoadBalancingClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/elastic-load-balancing/](https://capo-sdk.dev/services/elastic-load-balancing/)

## Installation

```
pip install capo-elastic-load-balancing
```

## Usage

```python
from capo_elastic_load_balancing import AsyncElasticLoadBalancingClient


async def main():
    async with AsyncElasticLoadBalancingClient() as elastic_load_balancing:
        # Example: call the add_tags operation
        response = await elastic_load_balancing.add_tags()
        print(response)
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_elastic_load_balancing import AsyncElasticLoadBalancingClient


async def main():
    async with AsyncElasticLoadBalancingClient() as elastic_load_balancing:
        # Example: paginate over describe_load_balancers
        async for item in elastic_load_balancing.iter_describe_load_balancers():
            print(item)
```

## Waiters

Waiters poll an operation until a resource reaches a desired state. If the operation supports waiters it will have a `wait_until_` prefixed method.

```python
from capo_elastic_load_balancing import AsyncElasticLoadBalancingClient


async def main():
    async with AsyncElasticLoadBalancingClient() as elastic_load_balancing:
        # Example: wait for any_instance_in_service
        await elastic_load_balancing.wait_until_any_instance_in_service(max_wait_time=300)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_elastic_load_balancing import AsyncElasticLoadBalancingClient
from capo_elastic_load_balancing.errors import AccessPointNotFoundException


async def main():
    async with AsyncElasticLoadBalancingClient() as elastic_load_balancing:
        try:
            await elastic_load_balancing.add_tags()
        except AccessPointNotFoundException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_elastic_load_balancing import AsyncElasticLoadBalancingClient


async def main():
    async with AsyncElasticLoadBalancingClient() as elastic_load_balancing:
        # Default: 3 attempts for every operation
        response = await elastic_load_balancing.add_tags()

        # Override per operation
        response = await elastic_load_balancing.add_tags(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await elastic_load_balancing.add_tags(config_overrides={"retry_max_attempts": 1})
```
