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
def _serialize_json(value: CreateTopicRequest) -> dict:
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
