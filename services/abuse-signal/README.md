# capo-abuse-signal: typed, async Python SDK for AWS Abuse Signal

`capo-abuse-signal` is a typed Python SDK for AWS Abuse Signal. It has an async client, `AsyncAbuseSignalClient`, for asyncio and trio, and a sync client, `AbuseSignalClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/abuse-signal/](https://capo-sdk.dev/services/abuse-signal/)

## Installation

```
pip install capo-abuse-signal
```

## Usage

```python
from capo_abuse_signal import AsyncAbuseSignalClient


async def main():
    async with AsyncAbuseSignalClient() as abuse_signal:
        # Example: call the create_abuse_report operation
        response = await abuse_signal.create_abuse_report()
        print(response["report_id"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_abuse_signal import AsyncAbuseSignalClient


async def main():
    async with AsyncAbuseSignalClient() as abuse_signal:
        # Example: paginate over list_abuse_report_statuses
        async for item in abuse_signal.iter_list_abuse_report_statuses():
            print(item)
```

## Waiters

Waiters poll an operation until a resource reaches a desired state. If the operation supports waiters it will have a `wait_until_` prefixed method.

```python
from capo_abuse_signal import AsyncAbuseSignalClient


async def main():
    async with AsyncAbuseSignalClient() as abuse_signal:
        # Example: wait for report_processing
        await abuse_signal.wait_until_report_processing(max_wait_time=300)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_abuse_signal import AsyncAbuseSignalClient
from capo_abuse_signal.errors import AccessDeniedException


async def main():
    async with AsyncAbuseSignalClient() as abuse_signal:
        try:
            await abuse_signal.create_abuse_report()
        except AccessDeniedException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_abuse_signal import AsyncAbuseSignalClient


async def main():
    async with AsyncAbuseSignalClient() as abuse_signal:
        # Default: 3 attempts for every operation
        response = await abuse_signal.create_abuse_report()

        # Override per operation
        response = await abuse_signal.create_abuse_report(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await abuse_signal.create_abuse_report(config_overrides={"retry_max_attempts": 1})
```
