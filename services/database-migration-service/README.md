# capo-database-migration-service: typed, async Python SDK for AWS Database Migration Service

`capo-database-migration-service` is a typed Python SDK for AWS Database Migration Service. It has an async client, `AsyncDatabaseMigrationServiceClient`, for asyncio and trio, and a sync client, `DatabaseMigrationServiceClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/database-migration-service/](https://capo-sdk.dev/services/database-migration-service/)

## Installation

```
pip install capo-database-migration-service
```

## Usage

```python
from capo_database_migration_service import AsyncDatabaseMigrationServiceClient


async def main():
    async with AsyncDatabaseMigrationServiceClient() as database_migration_service:
        # Example: call the add_tags_to_resource operation
        response = await database_migration_service.add_tags_to_resource()
        print(response)
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_database_migration_service import AsyncDatabaseMigrationServiceClient


async def main():
    async with AsyncDatabaseMigrationServiceClient() as database_migration_service:
        # Example: paginate over describe_applicable_individual_assessments
        async for item in database_migration_service.iter_describe_applicable_individual_assessments():
            print(item)
```

## Waiters

Waiters poll an operation until a resource reaches a desired state. If the operation supports waiters it will have a `wait_until_` prefixed method.

```python
from capo_database_migration_service import AsyncDatabaseMigrationServiceClient


async def main():
    async with AsyncDatabaseMigrationServiceClient() as database_migration_service:
        # Example: wait for test_connection_succeeds
        await database_migration_service.wait_until_test_connection_succeeds(max_wait_time=300)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_database_migration_service import AsyncDatabaseMigrationServiceClient
from capo_database_migration_service.errors import InvalidResourceStateFault


async def main():
    async with AsyncDatabaseMigrationServiceClient() as database_migration_service:
        try:
            await database_migration_service.add_tags_to_resource()
        except InvalidResourceStateFault as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_database_migration_service import AsyncDatabaseMigrationServiceClient


async def main():
    async with AsyncDatabaseMigrationServiceClient() as database_migration_service:
        # Default: 3 attempts for every operation
        response = await database_migration_service.add_tags_to_resource()

        # Override per operation
        response = await database_migration_service.add_tags_to_resource(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await database_migration_service.add_tags_to_resource(config_overrides={"retry_max_attempts": 1})
```
