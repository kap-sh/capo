# capo-amplifygen3: typed, async Python SDK for AWS Amplifygen3

`capo-amplifygen3` is a typed Python SDK for AWS Amplifygen3. It has an async client, `AsyncAmplifyGen3Client`, for asyncio and trio, and a sync client, `AmplifyGen3Client`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/amplifygen3/](https://capo-sdk.dev/services/amplifygen3/)

## Installation

```
pip install capo-amplifygen3
```

## Usage

```python
from capo_amplifygen3 import AsyncAmplifyGen3Client


async def main():
    async with AsyncAmplifyGen3Client() as amplify_gen3:
        # Example: call the delete_git_connection operation
        response = await amplify_gen3.delete_git_connection()
        print(response)
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_amplifygen3 import AsyncAmplifyGen3Client


async def main():
    async with AsyncAmplifyGen3Client() as amplify_gen3:
        # Example: paginate over list_access_controls
        async for item in amplify_gen3.iter_list_access_controls():
            print(item)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_amplifygen3 import AsyncAmplifyGen3Client
from capo_amplifygen3.errors import AccessDeniedException


async def main():
    async with AsyncAmplifyGen3Client() as amplify_gen3:
        try:
            await amplify_gen3.delete_git_connection()
        except AccessDeniedException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_amplifygen3 import AsyncAmplifyGen3Client


async def main():
    async with AsyncAmplifyGen3Client() as amplify_gen3:
        # Default: 3 attempts for every operation
        response = await amplify_gen3.delete_git_connection()

        # Override per operation
        response = await amplify_gen3.delete_git_connection(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await amplify_gen3.delete_git_connection(config_overrides={"retry_max_attempts": 1})
```
