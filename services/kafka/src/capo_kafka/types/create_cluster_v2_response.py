"""Generated from Smithy shape ``com.amazonaws.kafka#CreateClusterV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.cluster_state
    import capo_kafka.types.cluster_type


class CreateClusterV2Response(TypedDict, closed=True):
    cluster_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    cluster_name: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The name of the MSK cluster.</p>"""
    state: NotRequired["capo_kafka.types.cluster_state.ClusterState"]
    """<p>The state of the cluster. The possible states are ACTIVE, CREATING, DELETING, FAILED, HEALING, MAINTENANCE, REBOOTING_BROKER, and UPDATING.</p>"""
    cluster_type: NotRequired["capo_kafka.types.cluster_type.ClusterType"]
    """<p>The type of the cluster. The possible states are PROVISIONED or SERVERLESS.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateClusterV2Response:
    out: CreateClusterV2Response = {}  # type: ignore[typeddict-item]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    if data.get("state") is not None:
        import capo_kafka.types.cluster_state

        out["state"] = capo_kafka.types.cluster_state._deserialize_json(data["state"])
    if data.get("clusterType") is not None:
        import capo_kafka.types.cluster_type

        out["cluster_type"] = capo_kafka.types.cluster_type._deserialize_json(
            data["clusterType"]
        )
    return out
