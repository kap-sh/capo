"""Generated from Smithy shape ``com.amazonaws.kafka#ReplicatorSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__boolean
    import capo_kafka.types.__list_of_kafka_cluster_summary
    import capo_kafka.types.__list_of_replication_info_summary
    import capo_kafka.types.__string
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.replicator_state


class ReplicatorSummary(TypedDict, closed=True):
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time the replicator was created.</p>"""
    current_version: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The current version of the replicator.</p>"""
    is_replicator_reference: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>Whether this resource is a replicator reference.</p>"""
    kafka_clusters_summary: NotRequired[
        "capo_kafka.types.__list_of_kafka_cluster_summary.__listOfKafkaClusterSummary"
    ]
    """<p>Kafka Clusters used in setting up sources / targets for replication.</p>"""
    replication_info_summary_list: NotRequired[
        "capo_kafka.types.__list_of_replication_info_summary.__listOfReplicationInfoSummary"
    ]
    """<p>A list of summarized information of replications between clusters.</p>"""
    replicator_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the replicator.</p>"""
    replicator_name: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The name of the replicator.</p>"""
    replicator_resource_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the replicator resource in the region where the replicator was created.</p>"""
    replicator_state: NotRequired["capo_kafka.types.replicator_state.ReplicatorState"]
    """<p>State of the replicator.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReplicatorSummary:
    out: ReplicatorSummary = {}  # type: ignore[typeddict-item]
    if data.get("creationTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["creation_time"] = capo_kafka.types.__timestamp_iso8601._deserialize_json(
            data["creationTime"]
        )
    if data.get("currentVersion") is not None:
        out["current_version"] = data["currentVersion"]
    if data.get("isReplicatorReference") is not None:
        out["is_replicator_reference"] = data["isReplicatorReference"]
    if data.get("kafkaClustersSummary") is not None:
        import capo_kafka.types.__list_of_kafka_cluster_summary

        out["kafka_clusters_summary"] = (
            capo_kafka.types.__list_of_kafka_cluster_summary._deserialize_json(
                data["kafkaClustersSummary"]
            )
        )
    if data.get("replicationInfoSummaryList") is not None:
        import capo_kafka.types.__list_of_replication_info_summary

        out["replication_info_summary_list"] = (
            capo_kafka.types.__list_of_replication_info_summary._deserialize_json(
                data["replicationInfoSummaryList"]
            )
        )
    if data.get("replicatorArn") is not None:
        out["replicator_arn"] = data["replicatorArn"]
    if data.get("replicatorName") is not None:
        out["replicator_name"] = data["replicatorName"]
    if data.get("replicatorResourceArn") is not None:
        out["replicator_resource_arn"] = data["replicatorResourceArn"]
    if data.get("replicatorState") is not None:
        import capo_kafka.types.replicator_state

        out["replicator_state"] = capo_kafka.types.replicator_state._deserialize_json(
            data["replicatorState"]
        )
    return out
