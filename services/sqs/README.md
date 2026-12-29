# capo-sqs: typed, async Python SDK for AWS SQS

`capo-sqs` is a typed Python SDK for AWS SQS. `AsyncSQSClient` works with asyncio and trio, and `SQSClient` has the same methods for sync code. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

Every call names its queue by URL; `get_queue_url` looks one up by name. A message you receive stays in the queue, hidden from other consumers for its visibility timeout, until you delete it with its receipt handle.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/sqs/](https://capo-sdk.dev/services/sqs/)

## Install capo-sqs

```
pip install capo-sqs
```

## Send and receive SQS messages in Python

```python
import json

from capo_sqs import AsyncSQSClient


async def main():
    async with AsyncSQSClient(region="us-east-1") as sqs:
        queue_url = "https://sqs.us-east-1.amazonaws.com/123456789012/orders"

        # A message body is a string: send JSON for structured data
        response = await sqs.send_message(queue_url, json.dumps({"order_id": 1001}))
        print(response.get("message_id"))

        # Receive up to 10 messages, waiting up to 20 seconds for the first one
        response = await sqs.receive_message(queue_url, max_number_of_messages=10, wait_time_seconds=20)
        for message in response.get("messages", []):
            print(json.loads(message.get("body", "{}")))
            # Delete the message once it is handled, or it is delivered again when its
            # visibility timeout runs out. Every field of a message is optional in its type
            if "receipt_handle" in message:
                await sqs.delete_message(queue_url, message["receipt_handle"])
```

```python
from capo_sqs import SQSClient


def main():
    with SQSClient(region="us-east-1") as sqs:
        # The sync client: the same methods, without async and await
        queue_url = "https://sqs.us-east-1.amazonaws.com/123456789012/orders"
        sqs.send_message(queue_url, "hello")

        response = sqs.receive_message(queue_url, wait_time_seconds=20)
        for message in response.get("messages", []):
            print(message.get("body"))
            if "receipt_handle" in message:
                sqs.delete_message(queue_url, message["receipt_handle"])
```

## Consume an SQS queue with long polling

```python
from capo_sqs import AsyncSQSClient


async def main():
    async with AsyncSQSClient(region="us-east-1") as sqs:
        queue_url = "https://sqs.us-east-1.amazonaws.com/123456789012/orders"
        while True:
            # Long polling: wait up to 20 seconds, the most SQS allows, instead of
            # returning at once from an empty queue. Fewer empty receives, fewer requests
            response = await sqs.receive_message(
                queue_url,
                max_number_of_messages=10,
                wait_time_seconds=20,
            )
            for message in response.get("messages", []):
                # Process the message, then delete it. If processing fails or the
                # worker crashes, the message is not deleted and comes back later
                print(message.get("body"))
                if "receipt_handle" in message:
                    await sqs.delete_message(queue_url, message["receipt_handle"])
```

## Create an SQS queue and get its URL

```python
from capo_sqs import AsyncSQSClient


async def main():
    async with AsyncSQSClient(region="us-east-1") as sqs:
        # Queue attributes are strings, numbers included. Creating a queue that
        # already exists with the same attributes returns its URL
        response = await sqs.create_queue(
            "orders",
            attributes={"VisibilityTimeout": "60", "ReceiveMessageWaitTimeSeconds": "20"},
            tags={"team": "billing"},
        )
        print(response.get("queue_url"))

        # The URL of a queue that exists, by its name
        response = await sqs.get_queue_url("orders")
        if "queue_url" in response:
            queue_url = response["queue_url"]

            # About how many messages are waiting
            response = await sqs.get_queue_attributes(
                queue_url, attribute_names=["ApproximateNumberOfMessages"]
            )
            print(response.get("attributes", {}).get("ApproximateNumberOfMessages"))

        # The URLs of every queue whose name starts with orders, however many pages that takes
        async for url in sqs.iter_list_queues(queue_name_prefix="orders"):
            print(url)
```

## Send and delete SQS messages in batches

```python
import json

from capo_sqs import AsyncSQSClient


async def main():
    async with AsyncSQSClient(region="us-east-1") as sqs:
        queue_url = "https://sqs.us-east-1.amazonaws.com/123456789012/orders"

        # Up to 10 messages a request. Each entry has an id of your choosing,
        # unique within the batch, that the result refers to
        orders = [{"order_id": 1001}, {"order_id": 1002}, {"order_id": 1003}]
        response = await sqs.send_message_batch(
            queue_url,
            entries=[{"id": str(i), "message_body": json.dumps(order)} for i, order in enumerate(orders)],
        )
        # A batch can fail in part without raising: check each failed entry
        for failure in response["failed"]:
            print(failure["id"], failure["code"], failure.get("message"))

        response = await sqs.receive_message(queue_url, max_number_of_messages=10, wait_time_seconds=20)
        messages = response.get("messages", [])
        # An empty batch raises EmptyBatchRequest, so delete only when there is something to delete
        if messages:
            response = await sqs.delete_message_batch(
                queue_url,
                entries=[
                    {"id": str(i), "receipt_handle": message["receipt_handle"]}
                    for i, message in enumerate(messages)
                    if "receipt_handle" in message
                ],
            )
            for failure in response["failed"]:
                print(failure["id"], failure["code"])
```

## Use an SQS FIFO queue

```python
import json

from capo_sqs import AsyncSQSClient


async def main():
    async with AsyncSQSClient(region="us-east-1") as sqs:
        # A FIFO queue's name ends in .fifo. With content-based deduplication, the
        # deduplication id of a message is a hash of its body
        await sqs.create_queue(
            "orders.fifo",
            attributes={"FifoQueue": "true", "ContentBasedDeduplication": "true"},
        )

        queue_url = "https://sqs.us-east-1.amazonaws.com/123456789012/orders.fifo"
        # Messages of one group are delivered in the order they were sent, and none
        # of the group is delivered while one is being processed; groups do not wait
        # for each other
        await sqs.send_message(
            queue_url,
            json.dumps({"order_id": 1001, "status": "paid"}),
            message_group_id="customer-42",
            # A message whose deduplication id was sent in the last five minutes is
            # accepted but not delivered again. It overrides the hash of the body
            message_deduplication_id="order-1001-paid",
        )
```

## Send and read SQS message attributes

```python
import json

from capo_sqs import AsyncSQSClient


async def main():
    async with AsyncSQSClient(region="us-east-1") as sqs:
        queue_url = "https://sqs.us-east-1.amazonaws.com/123456789012/orders"

        # Metadata next to the body. The data type is String, Number or Binary;
        # a number goes in string_value
        await sqs.send_message(
            queue_url,
            json.dumps({"order_id": 1001}),
            message_attributes={
                "event": {"data_type": "String", "string_value": "order.created"},
                "priority": {"data_type": "Number", "string_value": "1"},
                "signature": {"data_type": "Binary", "binary_value": b"\x01\x02"},
            },
        )

        # Attributes come back only when asked for, by name or with All. System
        # attributes, which SQS sets, are asked for separately
        response = await sqs.receive_message(
            queue_url,
            message_attribute_names=["All"],
            message_system_attribute_names=["ApproximateReceiveCount", "SentTimestamp"],
            wait_time_seconds=20,
        )
        for message in response.get("messages", []):
            attributes = message.get("message_attributes", {})
            if "event" in attributes:
                print(attributes["event"].get("string_value"))
            # How often the message has been received, this time included
            print(message.get("attributes", {}).get("ApproximateReceiveCount"))
```

## Change the visibility timeout of an SQS message

```python
from capo_sqs import AsyncSQSClient


async def main():
    async with AsyncSQSClient(region="us-east-1") as sqs:
        queue_url = "https://sqs.us-east-1.amazonaws.com/123456789012/orders"

        # The messages of this receive stay hidden for 60 seconds instead of
        # the queue's VisibilityTimeout
        response = await sqs.receive_message(queue_url, visibility_timeout=60, wait_time_seconds=20)
        for message in response.get("messages", []):
            if "receipt_handle" not in message:
                continue
            receipt_handle = message["receipt_handle"]

            # Need more time: keep it hidden for another 5 minutes, counted from now
            await sqs.change_message_visibility(queue_url, receipt_handle, visibility_timeout=300)

            # Give up on it: 0 makes it visible again at once, for another consumer to retry
            await sqs.change_message_visibility(queue_url, receipt_handle, visibility_timeout=0)
```

## Use SQS locally with ElasticMQ or LocalStack

[ElasticMQ](https://github.com/softwaremill/elasticmq) runs in Docker:

```
docker run -p 9324:9324 softwaremill/elasticmq-native
```

```python
from capo_sqs import AsyncSQSClient, Credentials


async def main():
    async with AsyncSQSClient(
        region="us-east-1",
        # LocalStack listens on http://localhost:4566
        endpoint="http://localhost:9324",
        # Both take any credentials
        credentials=Credentials(access_key="local", secret_key="local"),
    ) as sqs:
        response = await sqs.create_queue("orders")
        if "queue_url" in response:
            await sqs.send_message(response["queue_url"], "hello")
```

## Handle SQS errors

```python
from capo_sqs import AsyncSQSClient
from capo_sqs.errors import QueueDoesNotExist, ServiceError


async def main():
    async with AsyncSQSClient(region="us-east-1") as sqs:
        # An error the API describes has its own class
        try:
            await sqs.get_queue_url("no-such-queue")
        except QueueDoesNotExist as e:
            print(e.code, e.message)

        # Any error SQS returns; one without a class of its own is an UnknownServiceError
        except ServiceError as e:
            print(e.code, e.message)
```

## Configure SQS retries

```python
from capo_sqs import AsyncSQSClient


async def main():
    async with AsyncSQSClient(region="us-east-1", retry_max_attempts=5) as sqs:
        queue_url = "https://sqs.us-east-1.amazonaws.com/123456789012/orders"

        # Throttling, server errors and network failures are retried. Every call
        # of this client gets five attempts instead of the default three
        await sqs.send_message(queue_url, "hello")
```

```python
from capo_sqs import AsyncSQSClient


async def main():
    async with AsyncSQSClient(region="us-east-1") as sqs:
        queue_url = "https://sqs.us-east-1.amazonaws.com/123456789012/orders"

        # No retries for this call
        await sqs.send_message(queue_url, "hello", config_overrides={"retry_max_attempts": 1})
```
