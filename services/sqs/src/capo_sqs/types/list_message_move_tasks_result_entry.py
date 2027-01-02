"""Generated from Smithy shape ``com.amazonaws.sqs#ListMessageMoveTasksResultEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sqs.types.long
    import capo_sqs.types.nullable_integer
    import capo_sqs.types.nullable_long
    import capo_sqs.types.string


class ListMessageMoveTasksResultEntry(TypedDict, closed=True):
    task_handle: NotRequired["capo_sqs.types.string.String"]
    """<p>An identifier associated with a message movement task. When this field is returned in the response of the <code>ListMessageMoveTasks</code> action, it is only populated for tasks that are in RUNNING status.</p>"""
    status: NotRequired["capo_sqs.types.string.String"]
    """<p>The status of the message movement task. Possible values are: RUNNING, COMPLETED, CANCELLING, CANCELLED, and FAILED.</p>"""
    source_arn: NotRequired["capo_sqs.types.string.String"]
    """<p>The ARN of the queue that contains the messages to be moved to another queue.</p>"""
    destination_arn: NotRequired["capo_sqs.types.string.String"]
    """<p>The ARN of the destination queue if it has been specified in the <code>StartMessageMoveTask</code> request. If a <code>DestinationArn</code> has not been specified in the <code>StartMessageMoveTask</code> request, this field value will be NULL.</p>"""
    max_number_of_messages_per_second: NotRequired[
        "capo_sqs.types.nullable_integer.NullableInteger"
    ]
    """<p>The number of messages to be moved per second (the message movement rate), if it has been specified in the <code>StartMessageMoveTask</code> request. If a <code>MaxNumberOfMessagesPerSecond</code> has not been specified in the <code>StartMessageMoveTask</code> request, this field value will be NULL.</p>"""
    approximate_number_of_messages_moved: "capo_sqs.types.long.Long"
    """<p>The approximate number of messages already moved to the destination queue.</p>"""
    approximate_number_of_messages_to_move: NotRequired[
        "capo_sqs.types.nullable_long.NullableLong"
    ]
    """<p>The number of messages to be moved from the source queue. This number is obtained at the time of starting the message movement task and is only included after the message movement task is selected to start.</p>"""
    failure_reason: NotRequired["capo_sqs.types.string.String"]
    """<p>The task failure reason (only included if the task status is FAILED).</p>"""
    started_timestamp: "capo_sqs.types.long.Long"
    """<p>The timestamp of starting the message movement task.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListMessageMoveTasksResultEntry:
    out: ListMessageMoveTasksResultEntry = {}  # type: ignore[typeddict-item]
    if data.get("TaskHandle") is not None:
        out["task_handle"] = data["TaskHandle"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("SourceArn") is not None:
        out["source_arn"] = data["SourceArn"]
    if data.get("DestinationArn") is not None:
        out["destination_arn"] = data["DestinationArn"]
    if data.get("MaxNumberOfMessagesPerSecond") is not None:
        out["max_number_of_messages_per_second"] = data["MaxNumberOfMessagesPerSecond"]
    if data.get("ApproximateNumberOfMessagesMoved") is not None:
        out["approximate_number_of_messages_moved"] = data[
            "ApproximateNumberOfMessagesMoved"
        ]
    else:
        out["approximate_number_of_messages_moved"] = 0
    if data.get("ApproximateNumberOfMessagesToMove") is not None:
        out["approximate_number_of_messages_to_move"] = data[
            "ApproximateNumberOfMessagesToMove"
        ]
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("StartedTimestamp") is not None:
        out["started_timestamp"] = data["StartedTimestamp"]
    else:
        out["started_timestamp"] = 0
    return out
