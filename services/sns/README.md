# capo-sns: typed, async Python SDK for AWS SNS

`capo-sns` is a typed Python SDK for AWS SNS. It has an async client, `AsyncSNSClient`, for asyncio and trio, and a sync client, `SNSClient`, with the same methods. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/sns/](https://capo-sdk.dev/services/sns/)

## Installation

```
pip install capo-sns
```

## Usage

```python
from capo_sns import AsyncSNSClient


async def main():
    async with AsyncSNSClient() as sns:
        # Example: call the add_permission operation
        response = await sns.add_permission()
        print(response)
```

## Pagination

Some operations in this SDK support pagination. If the operation supports pagination it will have an `iter_` prefixed method that returns an async iterator.

```python
from capo_sns import AsyncSNSClient


async def main():
    async with AsyncSNSClient() as sns:
        # Example: paginate over list_endpoints_by_platform_application
        async for item in sns.iter_list_endpoints_by_platform_application():
            print(item)
```

## Error Handling

The SDK raises exceptions for errors returned by the API. Catch them to handle failures gracefully.

```python
from capo_sns import AsyncSNSClient
from capo_sns.errors import AuthorizationErrorException


async def main():
    async with AsyncSNSClient() as sns:
        try:
            await sns.add_permission()
        except AuthorizationErrorException as e:
            print(f"Error: {e}")
            print(e.data)  # additional error data
```

## Retrying

The SDK retries failed operations automatically. Retry behaviour follows the Smithy specification: errors are retried based on their `is_retryable` and `is_throttling_error` attributes. Throttling errors use a longer base delay. Network-level failures (connection errors and timeouts) are also retried. Non-retryable errors, such as client errors without the `@retryable` trait, are raised immediately without further attempts.

The number of attempts defaults to 3 and can be changed at the client level via `retry_max_attempts`, or per call via `config_overrides`.

`retry_mode="adaptive"` (or `AWS_RETRY_MODE=adaptive`, or `retry_mode = adaptive` in the AWS profile) also slows the whole client down once the service starts throttling it, then speeds back up as requests succeed. The default is `standard`.

```python
from capo_sns import AsyncSNSClient


async def main():
    async with AsyncSNSClient() as sns:
        # Default: 3 attempts for every operation
        response = await sns.add_permission()

        # Override per operation
        response = await sns.add_permission(config_overrides={"retry_max_attempts": 5})

        # Disable retries for this call
        response = await sns.add_permission(config_overrides={"retry_max_attempts": 1})
```

## Verify messages sent to an HTTP endpoint

SNS can deliver messages to an HTTP(S) endpoint of yours. Anyone can send a request there, so SNS signs its messages, and you have to check the signature before you use one. `AsyncSNSMessageVerifier` does that, and `SNSMessageVerifier` is the same for sync code. They need an extra:

```
pip install "capo-sns[message-verifier]"
```

```python
from capo_sns import AsyncSNSClient, AsyncSNSMessageVerifier
from capo_sns.errors import InvalidMessageError

# Create one and keep it: it remembers the certificates it downloads
verifier = AsyncSNSMessageVerifier(
    topic_arns=["arn:aws:sns:us-east-1:123456789012:orders"]
)


async def handle(body: bytes) -> int:
    """Takes the body of a request and returns the status to answer with."""
    try:
        message = await verifier.parse_and_verify(body)
    except InvalidMessageError:
        return 403

    if message["type"] == "Notification":
        print(message["message"])
    elif message["type"] == "SubscriptionConfirmation":
        # SNS asks once whether you want the messages of the topic
        async with AsyncSNSClient(region="us-east-1") as sns:
            await sns.confirm_subscription(
                topic_arn=message["topic_arn"], token=message["token"]
            )
    return 200
```

`topic_arns` is required. SNS signs the messages of every topic, so a message from someone else's topic has a right signature too. Pass `None` only if you check `topic_arn` yourself.

If the certificate can't be downloaded, you get a `zapros.ZaprosError`. The message may be real, so answer with a 5xx status, and SNS sends it again. SNS can also deliver a message twice: remember the `message_id` if that matters.

The verifier downloads certificates from `https://sns.<region>.amazonaws.com` and checks their name and dates, like the AWS SDK for Java. It trusts HTTPS for the rest: AWS also recommends to check who issued a certificate, and the verifier doesn't. So an `http_handler` of your own has to check TLS certificates and must not follow redirects.

The result has only what the signature covers. `MessageAttributes` and `UnsubscribeURL` are left out, because whoever resends a message could have changed them.
