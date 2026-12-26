# capo-savingsplans: typed, async Python SDK for AWS Savingsplans

`capo-savingsplans` is a typed Python SDK for AWS Savingsplans. It has an async client, `AsyncsavingsplansClient`, for asyncio and trio, and a sync client, `savingsplansClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/savingsplans/](https://capo-sdk.dev/services/savingsplans/)

## Installation

```
pip install capo-savingsplans
```

## Usage

```python
from capo_savingsplans import AsyncsavingsplansClient


async def main():
    async with AsyncsavingsplansClient() as savingsplans:
        # Example: call the create_savings_plan operation
        response = await savingsplans.create_savings_plan()
        print(response["savings_plan_id"])
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_savingsplans import AsyncsavingsplansClient
from capo_savingsplans.errors import InternalServerException


async def main():
    async with AsyncsavingsplansClient() as savingsplans:
        try:
            await savingsplans.create_savings_plan()
        except InternalServerException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_savingsplans import AsyncsavingsplansClient


async def main():
    async with AsyncsavingsplansClient() as savingsplans:
        # Default: 3 attempts for every operation
        response = await savingsplans.create_savings_plan()

        # Override per operation
        response = await savingsplans.create_savings_plan(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await savingsplans.create_savings_plan(config_overrides={"retry_max_attempts": 1})
```
