"""Generated from Smithy shape ``com.amazonaws.kafka#UpdateBrokerTypeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.topic_reassignment


class UpdateBrokerTypeRequest(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the cluster.</p>"""
    current_version: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The cluster version that you want to change. After this operation completes successfully, the cluster will have a new version.</p>"""
    target_instance_type: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The type of Amazon EC2 instances to use for Kafka brokers. For in-place upgrades to Express, use the composite format to initiate mixed mode, the Express instance type to complete the upgrade, or the Standard instance type to rollback.</p>"""
    topic_reassignment: NotRequired[
        "capo_kafka.types.topic_reassignment.TopicReassignment"
    ]
    """<p>Controls automatic topic reassignment when entering mixed broker mode. When set to AUTO, MSK automatically reassigns all topics to the target broker type after adding new brokers. When set to MANUAL (default), customers manage topic reassignment using the StartTopicReassignment API. Only valid when targetInstanceType is a composite mixed-mode value. Must be set to MANUAL before completing the upgrade or rolling back.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateBrokerTypeRequest) -> dict:
    out: dict = {}
    if "current_version" in value:
        out["currentVersion"] = value["current_version"]
    if "target_instance_type" in value:
        out["targetInstanceType"] = value["target_instance_type"]
    if "topic_reassignment" in value:
        import capo_kafka.types.topic_reassignment

        out["topicReassignment"] = capo_kafka.types.topic_reassignment.serialize_json(
            value["topic_reassignment"]
        )
    return out


def deserialize_json(data: dict) -> UpdateBrokerTypeRequest:
    out: UpdateBrokerTypeRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("currentVersion") is not None:
        out["current_version"] = data["currentVersion"]
    if data.get("targetInstanceType") is not None:
        out["target_instance_type"] = data["targetInstanceType"]
    if data.get("topicReassignment") is not None:
        import capo_kafka.types.topic_reassignment

        out["topic_reassignment"] = (
            capo_kafka.types.topic_reassignment.deserialize_json(
                data["topicReassignment"]
            )
        )
    return out
