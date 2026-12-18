"""Generated from Smithy shape ``com.amazonaws.kafka#UpdateTopicRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__integer
    import capo_kafka.types.__string


class UpdateTopicRequest(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the cluster.</p>"""
    topic_name: "capo_kafka.types.__string.__string"
    """<p>The name of the topic to update configuration for.</p>"""
    configs: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The new topic configurations encoded as a Base64 string.</p>"""
    partition_count: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>The new total number of partitions for the topic.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateTopicRequest) -> dict:
    out: dict = {}
    if "configs" in value:
        out["configs"] = value["configs"]
    if "partition_count" in value:
        out["partitionCount"] = value["partition_count"]
    return out


def deserialize_json(data: dict) -> UpdateTopicRequest:
    out: UpdateTopicRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("TopicName") is not None:
        out["topic_name"] = data["TopicName"]
    else:
        out["topic_name"] = ""
    if data.get("configs") is not None:
        out["configs"] = data["configs"]
    if data.get("partitionCount") is not None:
        out["partition_count"] = data["partitionCount"]
    return out
