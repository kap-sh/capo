"""Generated from Smithy shape ``com.amazonaws.ssmsap#Resilience``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.cluster_status
    import capo_ssm_sap.types.operation_mode
    import capo_ssm_sap.types.replication_mode


class Resilience(TypedDict, closed=True):
    hsr_tier: NotRequired["str"]
    """<p>The tier of the component.</p>"""
    hsr_replication_mode: NotRequired[
        "capo_ssm_sap.types.replication_mode.ReplicationMode"
    ]
    """<p>The replication mode of the component.</p>"""
    hsr_operation_mode: NotRequired["capo_ssm_sap.types.operation_mode.OperationMode"]
    """<p>The operation mode of the component.</p>"""
    cluster_status: NotRequired["capo_ssm_sap.types.cluster_status.ClusterStatus"]
    """<p>The cluster status of the component.</p>"""
    enqueue_replication: NotRequired["bool"]
    """<p>Indicates if or not enqueue replication is enabled for the ASCS component.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Resilience:
    out: Resilience = {}  # type: ignore[typeddict-item]
    if data.get("HsrTier") is not None:
        out["hsr_tier"] = data["HsrTier"]
    if data.get("HsrReplicationMode") is not None:
        import capo_ssm_sap.types.replication_mode

        out["hsr_replication_mode"] = (
            capo_ssm_sap.types.replication_mode._deserialize_json(
                data["HsrReplicationMode"]
            )
        )
    if data.get("HsrOperationMode") is not None:
        import capo_ssm_sap.types.operation_mode

        out["hsr_operation_mode"] = capo_ssm_sap.types.operation_mode._deserialize_json(
            data["HsrOperationMode"]
        )
    if data.get("ClusterStatus") is not None:
        import capo_ssm_sap.types.cluster_status

        out["cluster_status"] = capo_ssm_sap.types.cluster_status._deserialize_json(
            data["ClusterStatus"]
        )
    if data.get("EnqueueReplication") is not None:
        out["enqueue_replication"] = data["EnqueueReplication"]
    return out
