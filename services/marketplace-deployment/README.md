# capo-marketplace-deployment: typed, async Python SDK for AWS Marketplace Deployment

`capo-marketplace-deployment` is a typed Python SDK for AWS Marketplace Deployment. It has an async client, `AsyncMarketplaceDeploymentClient`, for asyncio and trio, and a sync client, `MarketplaceDeploymentClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/marketplace-deployment/](https://capo-sdk.dev/services/marketplace-deployment/)

## Installation

```
pip install capo-marketplace-deployment
```

## Usage

```python
from capo_marketplace_deployment import AsyncMarketplaceDeploymentClient


async def main():
    async with AsyncMarketplaceDeploymentClient() as marketplace_deployment:
        # Example: call the get_deployment_configuration_job operation
        response = await marketplace_deployment.get_deployment_configuration_job()
        print(response["job_id"])
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_marketplace_deployment import AsyncMarketplaceDeploymentClient


async def main():
    async with AsyncMarketplaceDeploymentClient() as marketplace_deployment:
        # Example: paginate over list_deployment_configuration_jobs
        async for item in marketplace_deployment.iter_list_deployment_configuration_jobs():
            print(item)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_marketplace_deployment import AsyncMarketplaceDeploymentClient
from capo_marketplace_deployment.errors import AccessDeniedException


async def main():
    async with AsyncMarketplaceDeploymentClient() as marketplace_deployment:
        try:
            await marketplace_deployment.get_deployment_configuration_job()
        except AccessDeniedException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_marketplace_deployment import AsyncMarketplaceDeploymentClient


async def main():
    async with AsyncMarketplaceDeploymentClient() as marketplace_deployment:
        # Default: 3 attempts for every operation
        response = await marketplace_deployment.get_deployment_configuration_job()

        # Override per operation
        response = await marketplace_deployment.get_deployment_configuration_job(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await marketplace_deployment.get_deployment_configuration_job(config_overrides={"retry_max_attempts": 1})
```
