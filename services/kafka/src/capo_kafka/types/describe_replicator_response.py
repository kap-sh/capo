"""Generated from Smithy shape ``com.amazonaws.kafka#DescribeReplicatorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__boolean
    import capo_kafka.types.__list_of_kafka_cluster_description
    import capo_kafka.types.__list_of_replication_info_description
    import capo_kafka.types.__map_of__string
    import capo_kafka.types.__string
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.log_delivery
    import capo_kafka.types.replication_state_info
    import capo_kafka.types.replicator_state


class DescribeReplicatorResponse(TypedDict, closed=True):
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time when the replicator was created.</p>"""
    current_version: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The current version number of the replicator.</p>"""
    is_replicator_reference: NotRequired["capo_kafka.types.__boolean.__boolean"]
    """<p>Whether this resource is a replicator reference.</p>"""
    kafka_clusters: NotRequired[
        "capo_kafka.types.__list_of_kafka_cluster_description.__listOfKafkaClusterDescription"
    ]
    """<p>Kafka Clusters used in setting up sources / targets for replication.</p>"""
    replication_info_list: NotRequired[
        "capo_kafka.types.__list_of_replication_info_description.__listOfReplicationInfoDescription"
    ]
    """<p>A list of replication configurations, where each configuration targets a given source cluster to target cluster replication flow.</p>"""
    replicator_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the replicator.</p>"""
    replicator_description: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The description of the replicator.</p>"""
    replicator_name: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The name of the replicator.</p>"""
    replicator_resource_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the replicator resource in the region where the replicator was created.</p>"""
    replicator_state: NotRequired["capo_kafka.types.replicator_state.ReplicatorState"]
    """<p>State of the replicator.</p>"""
    service_execution_role_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the IAM role used by the replicator to access resources in the customer's account (e.g source and target clusters)</p>"""
    state_info: NotRequired[
        "capo_kafka.types.replication_state_info.ReplicationStateInfo"
    ]
    """<p>Details about the state of the replicator.</p>"""
    tags: NotRequired["capo_kafka.types.__map_of__string.__mapOf__string"]
    """<p>List of tags attached to the Replicator.</p>"""
    log_delivery: NotRequired["capo_kafka.types.log_delivery.LogDelivery"]
    """<p>Configuration for log delivery.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeReplicatorResponse:
    out: DescribeReplicatorResponse = {}  # type: ignore[typeddict-item]
    if data.get("creationTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["creation_time"] = capo_kafka.types.__timestamp_iso8601._deserialize_json(
            data["creationTime"]
        )
    if data.get("currentVersion") is not None:
        out["current_version"] = data["currentVersion"]
    if data.get("isReplicatorReference") is not None:
        out["is_replicator_reference"] = data["isReplicatorReference"]
    if data.get("kafkaClusters") is not None:
        import capo_kafka.types.__list_of_kafka_cluster_description

        out["kafka_clusters"] = (
            capo_kafka.types.__list_of_kafka_cluster_description._deserialize_json(
                data["kafkaClusters"]
            )
        )
    if data.get("replicationInfoList") is not None:
        import capo_kafka.types.__list_of_replication_info_description

        out["replication_info_list"] = (
            capo_kafka.types.__list_of_replication_info_description._deserialize_json(
                data["replicationInfoList"]
            )
        )
    if data.get("replicatorArn") is not None:
        out["replicator_arn"] = data["replicatorArn"]
    if data.get("replicatorDescription") is not None:
        out["replicator_description"] = data["replicatorDescription"]
    if data.get("replicatorName") is not None:
        out["replicator_name"] = data["replicatorName"]
    if data.get("replicatorResourceArn") is not None:
        out["replicator_resource_arn"] = data["replicatorResourceArn"]
    if data.get("replicatorState") is not None:
        import capo_kafka.types.replicator_state

        out["replicator_state"] = capo_kafka.types.replicator_state._deserialize_json(
            data["replicatorState"]
        )
    if data.get("serviceExecutionRoleArn") is not None:
        out["service_execution_role_arn"] = data["serviceExecutionRoleArn"]
    if data.get("stateInfo") is not None:
        import capo_kafka.types.replication_state_info

        out["state_info"] = capo_kafka.types.replication_state_info._deserialize_json(
            data["stateInfo"]
        )
    if data.get("tags") is not None:
        import capo_kafka.types.__map_of__string

        out["tags"] = capo_kafka.types.__map_of__string._deserialize_json(data["tags"])
    if data.get("logDelivery") is not None:
        import capo_kafka.types.log_delivery

        out["log_delivery"] = capo_kafka.types.log_delivery._deserialize_json(
            data["logDelivery"]
        )
    return out
