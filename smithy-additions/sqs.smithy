$version: "2.0"

namespace com.amazonaws.sqs

use capo#positional

apply AddPermission @positional(["QueueUrl", "Label"])
apply CancelMessageMoveTask @positional(["TaskHandle"])
apply ChangeMessageVisibility @positional(["QueueUrl", "ReceiptHandle"])
apply ChangeMessageVisibilityBatch @positional(["QueueUrl"])
apply CreateQueue @positional(["QueueName"])
apply DeleteMessage @positional(["QueueUrl", "ReceiptHandle"])
apply DeleteMessageBatch @positional(["QueueUrl"])
apply DeleteQueue @positional(["QueueUrl"])
apply GetQueueAttributes @positional(["QueueUrl"])
apply GetQueueUrl @positional(["QueueName"])
apply ListDeadLetterSourceQueues @positional(["QueueUrl"])
apply ListMessageMoveTasks @positional(["SourceArn"])
apply ListQueueTags @positional(["QueueUrl"])
apply PurgeQueue @positional(["QueueUrl"])
apply ReceiveMessage @positional(["QueueUrl"])
apply RemovePermission @positional(["QueueUrl", "Label"])
apply SendMessage @positional(["QueueUrl", "MessageBody"])
apply SendMessageBatch @positional(["QueueUrl"])
apply SetQueueAttributes @positional(["QueueUrl"])
apply StartMessageMoveTask @positional(["SourceArn"])
apply TagQueue @positional(["QueueUrl"])
apply UntagQueue @positional(["QueueUrl"])
