# capo-lambda: typed, async Python SDK for AWS Lambda

`capo-lambda` is a typed Python SDK for AWS Lambda. `AsyncLambdaClient` works with asyncio and trio, and `LambdaClient` has the same methods for sync code. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

The payload you send to a function and the one it returns are bytes: encode your event with `json.dumps(...).encode()` and decode the result with `json.loads`.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/lambda/](https://capo-sdk.dev/services/lambda/)

## Install capo-lambda

```
pip install capo-lambda
```

## Invoke a Lambda function from Python and read its result

```python
import json

from capo_lambda import AsyncLambdaClient


async def main():
    async with AsyncLambdaClient(region="us-east-1") as lambda_:
        # The event your handler receives, as JSON bytes
        response = await lambda_.invoke(
            function_name="my-function",
            payload=json.dumps({"name": "Ada"}).encode(),
        )

        # The payload is what the handler returned, as JSON bytes
        result = json.loads(response.get("payload", b"null"))
        print(response["status_code"], result)
```

```python
import json

from capo_lambda import LambdaClient


def main():
    with LambdaClient(region="us-east-1") as lambda_:
        # The sync client: the same methods, without async and await
        response = lambda_.invoke(function_name="my-function", payload=json.dumps({"name": "Ada"}).encode())
        print(json.loads(response.get("payload", b"null")))
```

## Check whether a Lambda function raised an error

```python
import base64
import json

from capo_lambda import AsyncLambdaClient


async def main():
    async with AsyncLambdaClient(region="us-east-1") as lambda_:
        # An exception in your handler is not raised here: the call succeeds,
        # function_error is set ("Unhandled") and the payload describes the error.
        # log_type="Tail" also returns the last 4 KB of the log, base64-encoded
        response = await lambda_.invoke(function_name="my-function", payload=b"{}", log_type="Tail")
        if "function_error" in response:
            error = json.loads(response.get("payload", b"{}"))
            print(error["errorType"], error["errorMessage"])
        print(base64.b64decode(response.get("log_result", "")).decode())
```

## Invoke a Lambda function asynchronously without waiting for the result

```python
import json

from capo_lambda import AsyncLambdaClient


async def main():
    async with AsyncLambdaClient(region="us-east-1") as lambda_:
        # Event queues the event and returns at once with status 202; Lambda runs
        # the function in the background and retries it if it fails
        response = await lambda_.invoke(
            function_name="my-function",
            payload=json.dumps({"order_id": 42}).encode(),
            invocation_type="Event",
        )
        print(response["status_code"])  # 202

        # DryRun checks the parameters and your permission to invoke the
        # function without running it, and returns status 204
        response = await lambda_.invoke(function_name="my-function", invocation_type="DryRun")
```

## Stream a Lambda function's response

```python
import json

from capo_lambda import AsyncLambdaClient


async def main():
    async with AsyncLambdaClient(region="us-east-1") as lambda_:
        # For a function that streams its response: chunks arrive as it writes them
        async with lambda_.invoke_with_response_stream(
            function_name="my-streaming-function",
            payload=json.dumps({"prompt": "Tell me a story"}).encode(),
        ) as response:
            if "event_stream" not in response:
                return
            async for event in response["event_stream"]:
                match event:
                    case {"PayloadChunk": {"payload": bytes() as chunk}}:
                        print(chunk.decode(), end="", flush=True)
                    # The last event; error_code is set if the function failed midway
                    case {"InvokeComplete": {"error_code": str() as code} as complete}:
                        print("\nfailed:", code, complete.get("error_details"))
```

## Create a Lambda function from a zip file

```python
from capo_lambda import AsyncLambdaClient


async def main():
    async with AsyncLambdaClient(region="us-east-1") as lambda_:
        # function.zip holds lambda_function.py, which defines lambda_handler(event, context)
        with open("function.zip", "rb") as f:
            code = f.read()

        # The role is the IAM role the function runs as
        await lambda_.create_function(
            function_name="my-function",
            role="arn:aws:iam::123456789012:role/my-function-role",
            code={"zip_file": code},
            runtime="python3.13",
            handler="lambda_function.lambda_handler",
        )

        # A new function is Pending for a few seconds: wait until it is Active
        # before invoking it
        await lambda_.wait_until_function_active_v2(function_name="my-function", max_wait_time=300)
```

## Update a Lambda function's code

```python
from capo_lambda import AsyncLambdaClient


async def main():
    async with AsyncLambdaClient(region="us-east-1") as lambda_:
        with open("function.zip", "rb") as f:
            await lambda_.update_function_code(function_name="my-function", zip_file=f.read())

        # The update finishes in the background. Until it does, invocations run the
        # old code and another update fails with ResourceConflictException
        await lambda_.wait_until_function_updated_v2(function_name="my-function", max_wait_time=300)
```

## Publish a Lambda version and point an alias to it

```python
from capo_lambda import AsyncLambdaClient


async def main():
    async with AsyncLambdaClient(region="us-east-1") as lambda_:
        # A version is a numbered snapshot of the code and settings that never changes;
        # an alias is a name that points to one, so callers keep the same name
        match await lambda_.publish_version(function_name="my-function"):
            case {"version": version}:
                await lambda_.create_alias(
                    function_name="my-function",
                    name="live",
                    function_version=version,
                )

        # Invoke the version the alias points to
        await lambda_.invoke(function_name="my-function", qualifier="live", payload=b"{}")
```

## List Lambda functions

```python
from capo_lambda import AsyncLambdaClient


async def main():
    async with AsyncLambdaClient(region="us-east-1") as lambda_:
        # Every function in the region, however many pages that takes
        async for function in lambda_.iter_list_functions():
            print(function.get("function_name"), function.get("runtime"), function.get("last_modified"))
```

## Handle Lambda errors

```python
from capo_lambda import AsyncLambdaClient
from capo_lambda.errors import ResourceNotFoundException, ServiceError, TooManyRequestsException


async def main():
    async with AsyncLambdaClient(region="us-east-1") as lambda_:
        # An error the API describes has its own class
        try:
            await lambda_.invoke(function_name="no-such-function", payload=b"{}")
        except ResourceNotFoundException as e:
            print(e.code, e.message)
        except TooManyRequestsException as e:
            # Throttled even after the client's retries; reason names the limit
            print("throttled:", e.data.get("reason"))

        # Any error Lambda returns; one without a class of its own is an UnknownServiceError
        except ServiceError as e:
            print(e.code, e.message)
```

## Configure Lambda retries

```python
from capo_lambda import AsyncLambdaClient


async def main():
    async with AsyncLambdaClient(region="us-east-1", retry_max_attempts=5) as lambda_:
        # Throttling, server errors and network failures are retried. Every call
        # of this client gets five attempts instead of the default three
        await lambda_.invoke(function_name="my-function", payload=b"{}")
```

```python
from capo_lambda import AsyncLambdaClient


async def main():
    async with AsyncLambdaClient(region="us-east-1") as lambda_:
        # No retries for this call
        await lambda_.invoke(
            function_name="my-function",
            payload=b"{}",
            config_overrides={"retry_max_attempts": 1},
        )
```
