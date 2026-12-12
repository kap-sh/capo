---
description: "Region, endpoint, retries and other settings, from client arguments, per-call overrides, the environment or ~/.aws/config. Plus interceptors and the HTTP client underneath."
---

Settings such as the region and the endpoint can be set in four places. For each setting, the first place that sets it wins:

| | Where | Applies to |
| --- | --- | --- |
| 1 | [`config_overrides` on a call](#per-call-overrides) | that call |
| 2 | [Client arguments](#client-arguments) | every call of that client |
| 3 | [Environment variables](#settings-in-environment-variables) | every client in the process |
| 4 | [The active profile in `~/.aws/config`](#settings-in-the-config-file) | every client in the process |

## Client arguments

Every setting is a client argument:

```python
from capo_s3 import AsyncS3Client

AsyncS3Client(region="eu-central-1")

# S3-compatible server (RustFS, MinIO, LocalStack, ...)
AsyncS3Client(
    endpoint="http://localhost:9000",
    force_path_style=True,
    region="us-east-1",
    credentials={"access_key": "rustfsadmin", "secret_key": "rustfsadmin"},
)

AsyncS3Client(use_fips=True)
AsyncS3Client(use_dual_stack=True)
AsyncS3Client(accelerate=True)  # S3 Transfer Acceleration
AsyncS3Client(retry_max_attempts=5)
```

| Argument | Setting |
| --- | --- |
| `region` | The AWS region |
| `endpoint` | A URL to send requests to instead of the AWS endpoint |
| `use_fips` | Use FIPS endpoints |
| `use_dual_stack` | Use dual-stack (IPv4 and IPv6) endpoints |
| `retry_max_attempts`, `retry_mode` | How failed calls are retried, see [Retrying](#retrying) |
| `credentials`, `credentials_provider`, `anonymous` | How requests are signed, see [Authentication](authentication.md) |
| `http_handler` | The HTTP client, see [Configuring the HTTP client](#configuring-the-http-client) |
| `operation_interceptors` | Code that wraps every call, see [Interceptors](#interceptors) |
| `protocol` | The wire protocol, for services that speak more than one, see [Wire protocols](#wire-protocols) |

Some services take more. S3, for example, has `force_path_style`, `accelerate`, `use_arn_region` and `disable_multi_region_access_points`. Each client's docstring lists all of its arguments.

## Per-call overrides

`config_overrides` changes settings for one call. It takes the same settings as the client, except `http_handler` and `credentials` (pass a `credentials_provider` instead):

```python
async with AsyncS3Client(region="eu-central-1") as s3:
    await s3.head_bucket("us-bucket", config_overrides={"region": "us-west-2"})
    await s3.head_bucket(
        "local",
        config_overrides={"endpoint": "http://localhost:9000", "force_path_style": True},
    )
```

## Settings in environment variables

```bash
export AWS_REGION=eu-central-1
export AWS_ENDPOINT_URL=http://localhost:4566
export AWS_MAX_ATTEMPTS=5
```

| Variable | Setting |
| --- | --- |
| `AWS_REGION` | `region` |
| `AWS_ENDPOINT_URL` | `endpoint`, for every service |
| `AWS_ENDPOINT_URL_<SERVICE>`, such as `AWS_ENDPOINT_URL_S3` | `endpoint`, for one service, see [Service-specific endpoints](#service-specific-endpoints) |
| `AWS_USE_FIPS_ENDPOINT` | `use_fips` |
| `AWS_USE_DUALSTACK_ENDPOINT` | `use_dual_stack` |
| `AWS_MAX_ATTEMPTS` | `retry_max_attempts` |
| `AWS_RETRY_MODE` | `retry_mode` |
| `AWS_PROFILE`, or `AWS_DEFAULT_PROFILE` | The profile to read from the config file |
| `AWS_CONFIG_FILE` | The config file, `~/.aws/config` by default |

`true` and `1` turn a yes/no setting on; any other value turns it off. `AWS_DEFAULT_REGION`, which boto3 reads, is not read: set `AWS_REGION`. The variables for credentials are in [Authentication](authentication.md#environment-variables).

## Settings in the config file

The active profile in `~/.aws/config`:

```ini
[profile dev]
region = eu-central-1
endpoint_url = http://localhost:4566
use_fips_endpoint = false
use_dualstack_endpoint = false
max_attempts = 5
retry_mode = standard
```

| Key | Setting |
| --- | --- |
| `region` | `region` |
| `endpoint_url` | `endpoint`, for every service |
| `services` | A `[services]` section with endpoints for single services, see [Service-specific endpoints](#service-specific-endpoints) |
| `use_fips_endpoint` | `use_fips` |
| `use_dualstack_endpoint` | `use_dual_stack` |
| `max_attempts` | `retry_max_attempts` |
| `retry_mode` | `retry_mode` |

## Service-specific endpoints

An endpoint for one service wins over the one for every service. To send S3 calls to a local server and everything else to LocalStack:

```bash
export AWS_ENDPOINT_URL_S3=http://localhost:9000
export AWS_ENDPOINT_URL=http://localhost:4566
```

Or in the config file, through a `[services]` section:

```ini
[profile dev]
endpoint_url = http://localhost:4566
services = local

[services local]
s3 =
  endpoint_url = http://localhost:9000
```

The order is `AWS_ENDPOINT_URL_<SERVICE>`, `AWS_ENDPOINT_URL`, the service's entry in `[services]`, then the profile's `endpoint_url`.

## When settings are read

Environment variables and the config file are read once, the first time a client of that service makes a call, and then reused for the life of the process. Changing them after that has no effect; pass client arguments instead.

## Wire protocols

Some services accept more than one wire protocol. Amazon CloudWatch, for example, speaks AWS JSON 1.0, AWS Query and Smithy RPC v2 CBOR. For those services the client takes a `protocol` argument, typed with exactly the protocols the service supports. The default is the same protocol the client has always used, so nothing changes unless you set it:

```python
from capo_cloudwatch import AsyncCloudWatchClient

# every call from this client goes out as RPC v2 CBOR
async with AsyncCloudWatchClient(region="eu-central-1", protocol="rpcv2Cbor") as cloudwatch:
    metrics = await cloudwatch.list_metrics(namespace="AWS/EC2")
```

Inputs, outputs and errors are the same whichever protocol carries them. A client of a service with a single protocol has no `protocol` argument. There is no environment variable or profile setting for it.

### Protocol for one call

```python
async with AsyncCloudWatchClient(region="eu-central-1") as cloudwatch:
    # AWS JSON 1.0, the default
    await cloudwatch.list_metrics(namespace="AWS/EC2")

    # this call only
    await cloudwatch.list_metrics(namespace="AWS/EC2", config_overrides={"protocol": "awsQuery"})
```

### The `cbor` extra

RPC v2 CBOR needs the `cbor2` package, which is an optional extra where CBOR is not the default:

```bash
uv add 'capo-cloudwatch[cbor]'
```

## Interceptors

Interceptors let you hook into the operation lifecycle. An operation interceptor receives the operation request and a `next` callable that invokes the rest of the chain, returning the operation response. You can inspect or modify the request before calling `next`, and inspect or modify the response after.

### Writing an interceptor

```python
import asyncio
from typing import Any, Awaitable, Callable

from capo_s3 import AsyncOperationRequest, AsyncOperationResponse, AsyncS3Client


async def debug_interceptor(
    request: AsyncOperationRequest[Any],
    next: Callable[[AsyncOperationRequest[Any]], Awaitable[AsyncOperationResponse]],
):
    print(request)
    response = await next(request)
    print(response)
    return response


async def main():
    async with AsyncS3Client(operation_interceptors=[debug_interceptor]) as client:
        async for item in client.iter_list_buckets():
            print(item)


asyncio.run(main())
```

For a sync client, write a plain function and type it with `OperationRequest` and `OperationResponse`.

### What an interceptor sees

- `request.input`: the operation's input, as a dict.
- `request.options`: the call's settings, such as `region`, `endpoint` and `retry_max_attempts`. It holds what the client and the call set; values from environment variables and the config file are filled in after the interceptor runs.
- `response.output`: the operation's output, as a dict.
- `response.response`: the raw HTTP response, with its status, headers and `context`.

### Order and retries

Interceptors run in list order, around everything else, once per call. Retries happen inside them, so an interceptor sees the output of the attempt that succeeded, or the exception from the last one.

### Interceptors for one call

`operation_interceptors` in `config_overrides` replaces the client's interceptors for that call:

```python
await client.list_buckets(config_overrides={"operation_interceptors": [debug_interceptor]})
```

### Interceptors and HTTP middleware

An operation interceptor sits between the operation request and the operation response, not at the HTTP layer. For HTTP-level middleware, see [Configuring the HTTP client](#configuring-the-http-client).

## Configuring the HTTP client

The SDK is built on [zapros](https://zapros.dev). You can pass your own HTTP handler via the `http_handler` argument, including any zapros middleware wrapping a network handler. This is the right place for HTTP-level concerns such as caching, mocks, or custom transports. See the [zapros handlers documentation](https://zapros.dev/handlers) for the available handlers and middlewares.

```python
import asyncio

from zapros import AsyncStdNetworkHandler, CacheMiddleware

from capo_s3 import AsyncS3Client


async def main():
    async with AsyncS3Client(
        http_handler=CacheMiddleware(AsyncStdNetworkHandler())
    ) as client:
        async for item in client.iter_list_buckets():
            print(item)


asyncio.run(main())
```

## Retrying

### What is retried

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

### Number of attempts

A call is tried 3 times by default. Change it for the client with `retry_max_attempts`, or for one call with `config_overrides`:

```python
from capo_s3 import AsyncS3Client


async with AsyncS3Client(retry_max_attempts=5) as s3:
    # 5 attempts, the client's setting
    await s3.head_object("bucket", "key")

    # 10 attempts for this call
    await s3.head_object("bucket", "key", config_overrides={"retry_max_attempts": 10})

    # no retries for this call
    await s3.head_object("bucket", "key", config_overrides={"retry_max_attempts": 1})
```

`AWS_MAX_ATTEMPTS` and the profile's `max_attempts` set it too.

### Retry modes

`retry_mode` is `"standard"` by default. `"adaptive"` also slows the whole client down while the service is throttling it, so its other calls back off too:

```python
AsyncS3Client(retry_mode="adaptive")
```

`AWS_RETRY_MODE` and the profile's `retry_mode` set it too. They also accept `legacy`, which behaves like `standard`.

### Streamed request bodies

A request body read from a plain iterator can be sent only once, so a call that fails after its body went out isn't retried. Pass a `Body` to make it retryable; see [Retryable uploads](streaming.md#retryable-uploads).
