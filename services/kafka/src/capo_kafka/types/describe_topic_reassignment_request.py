"""Generated from Smithy shape ``com.amazonaws.kafka#DescribeTopicReassignmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string


class DescribeTopicReassignmentRequest(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    topic_reassignment_operation_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the topic reassignment operation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeTopicReassignmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeTopicReassignmentRequest:
    out: DescribeTopicReassignmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("TopicReassignmentOperationArn") is not None:
        out["topic_reassignment_operation_arn"] = data["TopicReassignmentOperationArn"]
    else:
        out["topic_reassignment_operation_arn"] = ""
    return out
