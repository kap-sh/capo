# capo-route53-recovery-control-config: typed, async Python SDK for AWS Route53 Recovery Control Config

`capo-route53-recovery-control-config` is a typed Python SDK for AWS Route53 Recovery Control Config. It has an async client, `AsyncRoute53RecoveryControlConfigClient`, for asyncio and trio, and a sync client, `Route53RecoveryControlConfigClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/route53-recovery-control-config/](https://capo-sdk.dev/services/route53-recovery-control-config/)

## Installation

```
pip install capo-route53-recovery-control-config
```

## Usage

```python
from capo_route53_recovery_control_config import AsyncRoute53RecoveryControlConfigClient


async def main():
    async with AsyncRoute53RecoveryControlConfigClient() as route53_recovery_control_config:
        # Example: call the create_cluster operation
        response = await route53_recovery_control_config.create_cluster()
        print(response["cluster"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_route53_recovery_control_config import AsyncRoute53RecoveryControlConfigClient


async def main():
    async with AsyncRoute53RecoveryControlConfigClient() as route53_recovery_control_config:
        # Example: paginate over list_associated_route53_health_checks
        async for item in route53_recovery_control_config.iter_list_associated_route53_health_checks():
            print(item)
```

## Waiters

Waiters poll an operation until a resource reaches a desired state. If the operation supports waiters it will have a `wait_until_` prefixed method.

```python
from capo_route53_recovery_control_config import AsyncRoute53RecoveryControlConfigClient


async def main():
    async with AsyncRoute53RecoveryControlConfigClient() as route53_recovery_control_config:
        # Example: wait for cluster_created
        await route53_recovery_control_config.wait_until_cluster_created(max_wait_time=300)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_route53_recovery_control_config import AsyncRoute53RecoveryControlConfigClient
from capo_route53_recovery_control_config.errors import AccessDeniedException


async def main():
    async with AsyncRoute53RecoveryControlConfigClient() as route53_recovery_control_config:
        try:
            await route53_recovery_control_config.create_cluster()
        except AccessDeniedException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_route53_recovery_control_config import AsyncRoute53RecoveryControlConfigClient


async def main():
    async with AsyncRoute53RecoveryControlConfigClient() as route53_recovery_control_config:
        # Default: 3 attempts for every operation
        response = await route53_recovery_control_config.create_cluster()

        # Override per operation
        response = await route53_recovery_control_config.create_cluster(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await route53_recovery_control_config.create_cluster(config_overrides={"retry_max_attempts": 1})
```
