"""Generated from Smithy shape ``com.amazonaws.kafka#BrokerTypeUpgradeInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string_max2048
    import capo_kafka.types.topic_reassignment_mode


class BrokerTypeUpgradeInfo(TypedDict, closed=True):
    topic_reassignment_mode: NotRequired[
        "capo_kafka.types.topic_reassignment_mode.TopicReassignmentMode"
    ]
    """<p>How topics are reassigned to the Express brokers.</p>"""
    topic_reassignment_operation_arn: NotRequired[
        "capo_kafka.types.__string_max2048.__stringMax2048"
    ]
    """<p>The Amazon Resource Name (ARN) of the topic reassignment operation that Amazon MSK started for this upgrade. Present once that reassignment has started. Under MANUAL you start reassignments yourself, so Amazon MSK starts none.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BrokerTypeUpgradeInfo) -> dict:
    out: dict = {}
    if "topic_reassignment_mode" in value:
        import capo_kafka.types.topic_reassignment_mode

        out["topicReassignmentMode"] = (
            capo_kafka.types.topic_reassignment_mode.serialize_json(
                value["topic_reassignment_mode"]
            )
        )
    if "topic_reassignment_operation_arn" in value:
        out["topicReassignmentOperationArn"] = value["topic_reassignment_operation_arn"]
    return out


def deserialize_json(data: dict) -> BrokerTypeUpgradeInfo:
    out: BrokerTypeUpgradeInfo = {}  # type: ignore[typeddict-item]
    if data.get("topicReassignmentMode") is not None:
        import capo_kafka.types.topic_reassignment_mode

        out["topic_reassignment_mode"] = (
            capo_kafka.types.topic_reassignment_mode.deserialize_json(
                data["topicReassignmentMode"]
            )
        )
    if data.get("topicReassignmentOperationArn") is not None:
        out["topic_reassignment_operation_arn"] = data["topicReassignmentOperationArn"]
    return out
