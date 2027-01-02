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
def _deserialize_json(data: dict) -> DescribeTopicResponse:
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

        out["status"] = capo_kafka.types.topic_state._deserialize_json(data["status"])
    if data.get("replicaIds") is not None:
        import capo_kafka.types.__list_of__integer

        out["replica_ids"] = capo_kafka.types.__list_of__integer._deserialize_json(
            data["replicaIds"]
        )
    return out
