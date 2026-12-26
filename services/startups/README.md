# capo-startups: typed, async Python SDK for AWS Startups

`capo-startups` is a typed Python SDK for AWS Startups. It has an async client, `AsyncStartupsClient`, for asyncio and trio, and a sync client, `StartupsClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/startups/](https://capo-sdk.dev/services/startups/)

## Installation

```
pip install capo-startups
```

## Usage

```python
from capo_startups import AsyncStartupsClient


async def main():
    async with AsyncStartupsClient() as startups:
        # Example: call the get_spend_summary operation
        response = await startups.get_spend_summary()
        print(response["currency_unit"])
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_startups import AsyncStartupsClient
from capo_startups.errors import AccessDeniedException


async def main():
    async with AsyncStartupsClient() as startups:
        try:
            await startups.get_spend_summary()
        except AccessDeniedException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_startups import AsyncStartupsClient


async def main():
    async with AsyncStartupsClient() as startups:
        # Default: 3 attempts for every operation
        response = await startups.get_spend_summary()

        # Override per operation
        response = await startups.get_spend_summary(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await startups.get_spend_summary(config_overrides={"retry_max_attempts": 1})
```
