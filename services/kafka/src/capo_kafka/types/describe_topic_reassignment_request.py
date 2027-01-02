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
def _serialize_json(value: DescribeTopicReassignmentRequest) -> dict:
    out: dict = {}
    return out
