"""Generated from Smithy shape ``com.amazonaws.kafka#StopTopicReassignmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class StopTopicReassignmentRequest(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    topic_reassignment_operation_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the topic reassignment operation to stop.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StopTopicReassignmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> StopTopicReassignmentRequest:
    out: StopTopicReassignmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("TopicReassignmentOperationArn") is not None:
        out["topic_reassignment_operation_arn"] = data["TopicReassignmentOperationArn"]
    else:
        out["topic_reassignment_operation_arn"] = ""
    return out
