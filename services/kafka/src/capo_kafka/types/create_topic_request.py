"""Generated from Smithy shape ``com.amazonaws.kafka#CreateTopicRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__integer_min1
    import capo_kafka.types.__string


class CreateTopicRequest(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the cluster.</p>"""
    topic_name: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The name of the topic to create.</p>"""
    partition_count: NotRequired["capo_kafka.types.__integer_min1.__integerMin1"]
    """<p>The number of partitions for the topic.</p>"""
    replication_factor: NotRequired["capo_kafka.types.__integer_min1.__integerMin1"]
    """<p>The replication factor for the topic.</p>"""
    configs: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Topic configurations encoded as a Base64 string.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateTopicRequest) -> dict:
    out: dict = {}
    if "topic_name" in value:
        out["topicName"] = value["topic_name"]
    if "partition_count" in value:
        out["partitionCount"] = value["partition_count"]
    if "replication_factor" in value:
        out["replicationFactor"] = value["replication_factor"]
    if "configs" in value:
        out["configs"] = value["configs"]
    return out


def deserialize_json(data: dict) -> CreateTopicRequest:
    out: CreateTopicRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("topicName") is not None:
        out["topic_name"] = data["topicName"]
    if data.get("partitionCount") is not None:
        out["partition_count"] = data["partitionCount"]
    if data.get("replicationFactor") is not None:
        out["replication_factor"] = data["replicationFactor"]
    if data.get("configs") is not None:
        out["configs"] = data["configs"]
    return out
