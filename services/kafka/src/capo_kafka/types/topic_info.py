"""Generated from Smithy shape ``com.amazonaws.kafka#TopicInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__integer
    import capo_kafka.types.__list_of__integer
    import capo_kafka.types.__string


class TopicInfo(TypedDict, closed=True):
    topic_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the topic.</p>"""
    topic_name: NotRequired["capo_kafka.types.__string.__string"]
    """<p>Name for a topic.</p>"""
    replication_factor: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>Replication factor for a topic.</p>"""
    partition_count: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>Partition count for a topic.</p>"""
    out_of_sync_replica_count: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>Number of out-of-sync replicas for a topic.</p>"""
    replica_ids: NotRequired["capo_kafka.types.__list_of__integer.__listOf__integer"]
    """<p>The broker IDs hosting replicas of this topic's partitions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TopicInfo:
    out: TopicInfo = {}  # type: ignore[typeddict-item]
    if data.get("topicArn") is not None:
        out["topic_arn"] = data["topicArn"]
    if data.get("topicName") is not None:
        out["topic_name"] = data["topicName"]
    if data.get("replicationFactor") is not None:
        out["replication_factor"] = data["replicationFactor"]
    if data.get("partitionCount") is not None:
        out["partition_count"] = data["partitionCount"]
    if data.get("outOfSyncReplicaCount") is not None:
        out["out_of_sync_replica_count"] = data["outOfSyncReplicaCount"]
    if data.get("replicaIds") is not None:
        import capo_kafka.types.__list_of__integer

        out["replica_ids"] = capo_kafka.types.__list_of__integer._deserialize_json(
            data["replicaIds"]
        )
    return out
