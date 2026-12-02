"""Generated from Smithy shape ``com.amazonaws.kafka#DescribeTopicResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__integer
    import capo_kafka.types.__list_of__integer
    import capo_kafka.types.__string
    import capo_kafka.types.topic_state


class DescribeTopicResponse(TypedDict, closed=True):
    topic_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the topic.</p>"""
    topic_name: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Kafka topic name of the topic.</p>"""
    replication_factor: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>The replication factor of the topic.</p>"""
    partition_count: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>The partition count of the topic.</p>"""
    configs: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Topic configurations encoded as a Base64 string.</p>"""
    status: NotRequired["capo_kafka.types.topic_state.TopicState"]
    """<p>The status of the topic.</p>"""
    replica_ids: NotRequired["capo_kafka.types.__list_of__integer.__listOf__integer"]
    """<p>The broker IDs hosting replicas of this topic's partitions.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeTopicResponse) -> dict:
    out: dict = {}
    if "topic_arn" in value:
        out["topicArn"] = value["topic_arn"]
    if "topic_name" in value:
        out["topicName"] = value["topic_name"]
    if "replication_factor" in value:
        out["replicationFactor"] = value["replication_factor"]
    if "partition_count" in value:
        out["partitionCount"] = value["partition_count"]
    if "configs" in value:
        out["configs"] = value["configs"]
    if "status" in value:
        import capo_kafka.types.topic_state

        out["status"] = capo_kafka.types.topic_state.serialize_json(value["status"])
    if "replica_ids" in value:
        import capo_kafka.types.__list_of__integer

        out["replicaIds"] = capo_kafka.types.__list_of__integer.serialize_json(
            value["replica_ids"]
        )
    return out


def deserialize_json(data: dict) -> DescribeTopicResponse:
    out: DescribeTopicResponse = {}  # type: ignore[typeddict-item]
    if data.get("topicArn") is not None:
        out["topic_arn"] = data["topicArn"]
    if data.get("topicName") is not None:
        out["topic_name"] = data["topicName"]
    if data.get("replicationFactor") is not None:
        out["replication_factor"] = data["replicationFactor"]
    if data.get("partitionCount") is not None:
        out["partition_count"] = data["partitionCount"]
    if data.get("configs") is not None:
        out["configs"] = data["configs"]
    if data.get("status") is not None:
        import capo_kafka.types.topic_state

        out["status"] = capo_kafka.types.topic_state.deserialize_json(data["status"])
    if data.get("replicaIds") is not None:
        import capo_kafka.types.__list_of__integer

        out["replica_ids"] = capo_kafka.types.__list_of__integer.deserialize_json(
            data["replicaIds"]
        )
    return out
