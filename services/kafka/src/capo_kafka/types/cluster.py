"""Generated from Smithy shape ``com.amazonaws.kafka#Cluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__map_of__string
    import capo_kafka.types.__string
    import capo_kafka.types.__timestamp_iso8601
    import capo_kafka.types.cluster_state
    import capo_kafka.types.cluster_type
    import capo_kafka.types.provisioned
    import capo_kafka.types.serverless
    import capo_kafka.types.state_info


class Cluster(TypedDict, closed=True):
    active_operation_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies a cluster operation.</p>"""
    cluster_type: NotRequired["capo_kafka.types.cluster_type.ClusterType"]
    """<p>Cluster Type.</p>"""
    cluster_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the cluster.</p>"""
    cluster_name: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The name of the cluster.</p>"""
    creation_time: NotRequired[
        "capo_kafka.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time when the cluster was created.</p>"""
    current_version: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The current version of the MSK cluster.</p>"""
    state: NotRequired["capo_kafka.types.cluster_state.ClusterState"]
    """<p>The state of the cluster. The possible states are ACTIVE, CREATING, DELETING, FAILED, HEALING, MAINTENANCE, REBOOTING_BROKER, and UPDATING.</p>"""
    state_info: NotRequired["capo_kafka.types.state_info.StateInfo"]
    """<p>State Info for the Amazon MSK cluster.</p>"""
    tags: NotRequired["capo_kafka.types.__map_of__string.__mapOf__string"]
    """<p>Tags attached to the cluster.</p>"""
    provisioned: NotRequired["capo_kafka.types.provisioned.Provisioned"]
    """<p>Information about the provisioned cluster.</p>"""
    serverless: NotRequired["capo_kafka.types.serverless.Serverless"]
    """<p>Information about the serverless cluster.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Cluster:
    out: Cluster = {}  # type: ignore[typeddict-item]
    if data.get("activeOperationArn") is not None:
        out["active_operation_arn"] = data["activeOperationArn"]
    if data.get("clusterType") is not None:
        import capo_kafka.types.cluster_type

        out["cluster_type"] = capo_kafka.types.cluster_type._deserialize_json(
            data["clusterType"]
        )
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    if data.get("creationTime") is not None:
        import capo_kafka.types.__timestamp_iso8601

        out["creation_time"] = capo_kafka.types.__timestamp_iso8601._deserialize_json(
            data["creationTime"]
        )
    if data.get("currentVersion") is not None:
        out["current_version"] = data["currentVersion"]
    if data.get("state") is not None:
        import capo_kafka.types.cluster_state

        out["state"] = capo_kafka.types.cluster_state._deserialize_json(data["state"])
    if data.get("stateInfo") is not None:
        import capo_kafka.types.state_info

        out["state_info"] = capo_kafka.types.state_info._deserialize_json(
            data["stateInfo"]
        )
    if data.get("tags") is not None:
        import capo_kafka.types.__map_of__string

        out["tags"] = capo_kafka.types.__map_of__string._deserialize_json(data["tags"])
    if data.get("provisioned") is not None:
        import capo_kafka.types.provisioned

        out["provisioned"] = capo_kafka.types.provisioned._deserialize_json(
            data["provisioned"]
        )
    if data.get("serverless") is not None:
        import capo_kafka.types.serverless

        out["serverless"] = capo_kafka.types.serverless._deserialize_json(
            data["serverless"]
        )
    return out
