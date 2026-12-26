# capo-groundstation: typed, async Python SDK for AWS Groundstation

`capo-groundstation` is a typed Python SDK for AWS Groundstation. It has an async client, `AsyncGroundStationClient`, for asyncio and trio, and a sync client, `GroundStationClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/groundstation/](https://capo-sdk.dev/services/groundstation/)

## Installation

```
pip install capo-groundstation
```

## Usage

```python
from capo_groundstation import AsyncGroundStationClient


async def main():
    async with AsyncGroundStationClient() as ground_station:
        # Example: call the get_agent_task_response_url operation
        response = await ground_station.get_agent_task_response_url()
        print(response["agent_id"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_groundstation import AsyncGroundStationClient


async def main():
    async with AsyncGroundStationClient() as ground_station:
        # Example: paginate over list_configs
        async for item in ground_station.iter_list_configs():
            print(item)
```

## Waiters

Waiters poll an operation until a resource reaches a desired state. If the operation supports waiters it will have a `wait_until_` prefixed method.

```python
from capo_groundstation import AsyncGroundStationClient


async def main():
    async with AsyncGroundStationClient() as ground_station:
        # Example: wait for contact_scheduled
        await ground_station.wait_until_contact_scheduled(max_wait_time=300)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_groundstation import AsyncGroundStationClient
from capo_groundstation.errors import DependencyException


async def main():
    async with AsyncGroundStationClient() as ground_station:
        try:
            await ground_station.get_agent_task_response_url()
        except DependencyException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_groundstation import AsyncGroundStationClient


async def main():
    async with AsyncGroundStationClient() as ground_station:
        # Default: 3 attempts for every operation
        response = await ground_station.get_agent_task_response_url()

        # Override per operation
        response = await ground_station.get_agent_task_response_url(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await ground_station.get_agent_task_response_url(config_overrides={"retry_max_attempts": 1})
```
