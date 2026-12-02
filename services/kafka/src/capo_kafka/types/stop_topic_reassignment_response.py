"""Generated from Smithy shape ``com.amazonaws.kafka#StopTopicReassignmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string_max2048
    import capo_kafka.types.topic_reassignment_status


class StopTopicReassignmentResponse(TypedDict, closed=True):
    status: NotRequired[
        "capo_kafka.types.topic_reassignment_status.TopicReassignmentStatus"
    ]
    """<p>The current status of the operation. Will be STOPPING.</p>"""
    topic_reassignment_operation_arn: NotRequired[
        "capo_kafka.types.__string_max2048.__stringMax2048"
    ]
    """<p>The Amazon Resource Name (ARN) of the topic reassignment operation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StopTopicReassignmentResponse) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_kafka.types.topic_reassignment_status

        out["status"] = capo_kafka.types.topic_reassignment_status.serialize_json(
            value["status"]
        )
    if "topic_reassignment_operation_arn" in value:
        out["topicReassignmentOperationArn"] = value["topic_reassignment_operation_arn"]
    return out


def deserialize_json(data: dict) -> StopTopicReassignmentResponse:
    out: StopTopicReassignmentResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_kafka.types.topic_reassignment_status

        out["status"] = capo_kafka.types.topic_reassignment_status.deserialize_json(
            data["status"]
        )
    if data.get("topicReassignmentOperationArn") is not None:
        out["topic_reassignment_operation_arn"] = data["topicReassignmentOperationArn"]
    return out
