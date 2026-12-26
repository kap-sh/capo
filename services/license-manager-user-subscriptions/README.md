# capo-license-manager-user-subscriptions: typed, async Python SDK for AWS License Manager User Subscriptions

`capo-license-manager-user-subscriptions` is a typed Python SDK for AWS License Manager User Subscriptions. It has an async client, `AsyncLicenseManagerUserSubscriptionsClient`, for asyncio and trio, and a sync client, `LicenseManagerUserSubscriptionsClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/license-manager-user-subscriptions/](https://capo-sdk.dev/services/license-manager-user-subscriptions/)

## Installation

```
pip install capo-license-manager-user-subscriptions
```

## Usage

```python
from capo_license_manager_user_subscriptions import AsyncLicenseManagerUserSubscriptionsClient


async def main():
    async with AsyncLicenseManagerUserSubscriptionsClient() as license_manager_user_subscriptions:
        # Example: call the associate_user operation
        response = await license_manager_user_subscriptions.associate_user()
        print(response["instance_user_summary"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_license_manager_user_subscriptions import AsyncLicenseManagerUserSubscriptionsClient


async def main():
    async with AsyncLicenseManagerUserSubscriptionsClient() as license_manager_user_subscriptions:
        # Example: paginate over list_identity_providers
        async for item in license_manager_user_subscriptions.iter_list_identity_providers():
            print(item)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_license_manager_user_subscriptions import AsyncLicenseManagerUserSubscriptionsClient
from capo_license_manager_user_subscriptions.errors import AccessDeniedException


async def main():
    async with AsyncLicenseManagerUserSubscriptionsClient() as license_manager_user_subscriptions:
        try:
            await license_manager_user_subscriptions.associate_user()
        except AccessDeniedException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_license_manager_user_subscriptions import AsyncLicenseManagerUserSubscriptionsClient


async def main():
    async with AsyncLicenseManagerUserSubscriptionsClient() as license_manager_user_subscriptions:
        # Default: 3 attempts for every operation
        response = await license_manager_user_subscriptions.associate_user()

        # Override per operation
        response = await license_manager_user_subscriptions.associate_user(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await license_manager_user_subscriptions.associate_user(config_overrides={"retry_max_attempts": 1})
```
