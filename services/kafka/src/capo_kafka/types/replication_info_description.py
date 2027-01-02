"""Generated from Smithy shape ``com.amazonaws.kafka#ReplicationInfoDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.consumer_group_replication
    import capo_kafka.types.target_compression_type
    import capo_kafka.types.topic_replication


class ReplicationInfoDescription(TypedDict, closed=True):
    consumer_group_replication: NotRequired[
        "capo_kafka.types.consumer_group_replication.ConsumerGroupReplication"
    ]
    """<p>Configuration relating to consumer group replication.</p>"""
    source_kafka_cluster_alias: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The alias of the source Kafka cluster.</p>"""
    target_compression_type: NotRequired[
        "capo_kafka.types.target_compression_type.TargetCompressionType"
    ]
    """<p>The compression type to use when producing records to target cluster.</p>"""
    target_kafka_cluster_alias: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The alias of the target Kafka cluster.</p>"""
    topic_replication: NotRequired[
        "capo_kafka.types.topic_replication.TopicReplication"
    ]
    """<p>Configuration relating to topic replication.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReplicationInfoDescription:
    out: ReplicationInfoDescription = {}  # type: ignore[typeddict-item]
    if data.get("consumerGroupReplication") is not None:
        import capo_kafka.types.consumer_group_replication

        out["consumer_group_replication"] = (
            capo_kafka.types.consumer_group_replication._deserialize_json(
                data["consumerGroupReplication"]
            )
        )
    if data.get("sourceKafkaClusterAlias") is not None:
        out["source_kafka_cluster_alias"] = data["sourceKafkaClusterAlias"]
    if data.get("targetCompressionType") is not None:
        import capo_kafka.types.target_compression_type

        out["target_compression_type"] = (
            capo_kafka.types.target_compression_type._deserialize_json(
                data["targetCompressionType"]
            )
        )
    if data.get("targetKafkaClusterAlias") is not None:
        out["target_kafka_cluster_alias"] = data["targetKafkaClusterAlias"]
    if data.get("topicReplication") is not None:
        import capo_kafka.types.topic_replication

        out["topic_replication"] = capo_kafka.types.topic_replication._deserialize_json(
            data["topicReplication"]
        )
    return out
