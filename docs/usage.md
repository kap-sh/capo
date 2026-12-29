---
description: "Async and sync clients, typed inputs and outputs, and how errors are raised."
---

## Async/Sync Usage

Every service has an async client and a sync client with the same methods. The async one is prefixed with `Async`.

### Async client

```python
from capo_s3 import AsyncS3Client

async def main():
    async with AsyncS3Client() as s3:
        response = await s3.create_bucket("capo")
        print(response)
```

Async clients run on asyncio and on [trio](https://trio.readthedocs.io).

### Sync client

The same, without the `Async` prefix and without `await`:

```python
from capo_s3 import S3Client

with S3Client() as s3:
    response = s3.create_bucket("capo")
    print(response)
```

## Input/Output Types

### Nested inputs

Inputs are keyword arguments, and nested values are plain dicts. They are typed with [TypedDicts](https://docs.python.org/3/library/typing.html#typing.TypedDict), so your editor completes them and your type checker checks them, and there is nothing to import:

```python
from capo_s3 import AsyncS3Client

async with AsyncS3Client() as s3:
    response = await s3.create_bucket(
        "my-bucket",
        create_bucket_configuration={"location_constraint": "eu-central-1"},
    )

print(response.get("location"))
```

### Outputs as inputs

Outputs are TypedDicts too, made of the same types as the inputs, so a value from one response can go straight into another call:

```python
tags = await s3.get_bucket_tagging("my-bucket")
await s3.put_bucket_tagging("my-other-bucket", tagging={"tag_set": tags["tag_set"]})
```

### Importing types

You can still import the types, for example to annotate your own code. Each one lives in its own module under `capo_<service>.types`, such as `capo_s3.types.tagging.Tagging`.

### Unions

A union is an alias of single-key TypedDicts, one per variant, named `<Union><Variant>Member`. A TypedDict is also a constructor that returns a plain dict, so you can build a variant by calling it:

```python
from capo_bedrock_runtime.types.content_block import (
    ContentBlock,
    ContentBlockImageMember,
    ContentBlockTextMember,
)

content: list[ContentBlock] = [
    ContentBlockTextMember(text="What's in this picture?"),
    ContentBlockImageMember(image={"format": "png", "source": {"bytes": image}}),
]
```

## Error Handling

### Service errors

An error that AWS returns is raised as an exception. Each error the service models has its own class in `capo_<service>.errors`, and the error's fields are in `data`:

```python
from capo_dynamodb import AsyncDynamoDBClient
from capo_dynamodb.errors import ConditionalCheckFailedException

async with AsyncDynamoDBClient() as dynamodb:
    try:
        await dynamodb.put_item(
            table_name="users",
            item={"id": {"S": "42"}, "name": {"S": "Vito"}},
            condition_expression="attribute_not_exists(id)",
            return_values_on_condition_check_failure="ALL_OLD",
        )
    except ConditionalCheckFailedException as e:
        print(e.code, e.message)
        print(e.data.get("item"))  # the item that is already there
```

Every service error also has `fault` (`"client"` or `"server"`), `is_retryable`, `is_throttling_error`, and `response`, the raw HTTP response.

### Errors an operation can raise

Each operation's docstring lists the errors it can raise.

### Unknown errors

An error code the client doesn't model is raised as `UnknownServiceError`, with `code` and `message` taken from the response. So is an error response the client can't read, such as an HTML page from a proxy; then only `response` tells you what happened.

### Error classes

Every package has the same classes in `capo_<service>.errors`:

| Class | Raised when |
| --- | --- |
| `<Service>Error`, such as `S3Error` | Base class of every class below |
| `ServiceError` | AWS returned an error. Base class of the modeled errors and of `UnknownServiceError` |
| `UnknownServiceError` | AWS returned an error the client doesn't model, or one it can't read |
| `SerializationError` | An input can't be sent, such as an unknown union variant |
| `DeserializationError` | A response can't be read, or lacks a required structure |
| `WaiterFailedError`, `WaiterTimeoutError` | A waiter failed or ran out of time |

Errors from finding credentials are listed in [Authentication](authentication.md#errors).
