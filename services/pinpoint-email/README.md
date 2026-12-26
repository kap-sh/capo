# capo-pinpoint-email: typed, async Python SDK for AWS Pinpoint Email

`capo-pinpoint-email` is a typed Python SDK for AWS Pinpoint Email. It has an async client, `AsyncPinpointEmailClient`, for asyncio and trio, and a sync client, `PinpointEmailClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/pinpoint-email/](https://capo-sdk.dev/services/pinpoint-email/)

## Installation

```
pip install capo-pinpoint-email
```

## Usage

```python
from capo_pinpoint_email import AsyncPinpointEmailClient


async def main():
    async with AsyncPinpointEmailClient() as pinpoint_email:
        # Example: call the create_configuration_set operation
        response = await pinpoint_email.create_configuration_set()
        print(response)
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_pinpoint_email import AsyncPinpointEmailClient


async def main():
    async with AsyncPinpointEmailClient() as pinpoint_email:
        # Example: paginate over get_dedicated_ips
        async for item in pinpoint_email.iter_get_dedicated_ips():
            print(item)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_pinpoint_email import AsyncPinpointEmailClient
from capo_pinpoint_email.errors import AlreadyExistsException


async def main():
    async with AsyncPinpointEmailClient() as pinpoint_email:
        try:
            await pinpoint_email.create_configuration_set()
        except AlreadyExistsException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_pinpoint_email import AsyncPinpointEmailClient


async def main():
    async with AsyncPinpointEmailClient() as pinpoint_email:
        # Default: 3 attempts for every operation
        response = await pinpoint_email.create_configuration_set()

        # Override per operation
        response = await pinpoint_email.create_configuration_set(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await pinpoint_email.create_configuration_set(config_overrides={"retry_max_attempts": 1})
```
