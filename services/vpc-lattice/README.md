# capo-vpc-lattice: typed, async Python SDK for AWS VPC Lattice

`capo-vpc-lattice` is a typed Python SDK for AWS VPC Lattice. It has an async client, `AsyncVPCLatticeClient`, for asyncio and trio, and a sync client, `VPCLatticeClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/vpc-lattice/](https://capo-sdk.dev/services/vpc-lattice/)

## Installation

```
pip install capo-vpc-lattice
```

## Usage

```python
from capo_vpc_lattice import AsyncVPCLatticeClient


async def main():
    async with AsyncVPCLatticeClient() as vpc_lattice:
        # Example: call the batch_update_rule operation
        response = await vpc_lattice.batch_update_rule()
        print(response["successful"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_vpc_lattice import AsyncVPCLatticeClient


async def main():
    async with AsyncVPCLatticeClient() as vpc_lattice:
        # Example: paginate over list_service_network_vpc_endpoint_associations
        async for item in vpc_lattice.iter_list_service_network_vpc_endpoint_associations():
            print(item)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_vpc_lattice import AsyncVPCLatticeClient
from capo_vpc_lattice.errors import AccessDeniedException


async def main():
    async with AsyncVPCLatticeClient() as vpc_lattice:
        try:
            await vpc_lattice.batch_update_rule()
        except AccessDeniedException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_vpc_lattice import AsyncVPCLatticeClient


async def main():
    async with AsyncVPCLatticeClient() as vpc_lattice:
        # Default: 3 attempts for every operation
        response = await vpc_lattice.batch_update_rule()

        # Override per operation
        response = await vpc_lattice.batch_update_rule(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await vpc_lattice.batch_update_rule(config_overrides={"retry_max_attempts": 1})
```
