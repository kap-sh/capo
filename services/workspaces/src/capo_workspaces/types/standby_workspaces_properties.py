"""Generated from Smithy shape ``com.amazonaws.workspaces#StandbyWorkspacesProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.data_replication
    import capo_workspaces.types.timestamp
    import capo_workspaces.types.workspace_id


class StandbyWorkspacesProperties(TypedDict, closed=True):
    standby_workspace_id: NotRequired["capo_workspaces.types.workspace_id.WorkspaceId"]
    """<p>The identifier of the standby WorkSpace</p>"""
    data_replication: NotRequired[
        "capo_workspaces.types.data_replication.DataReplication"
    ]
    """<p>Indicates whether data replication is enabled, and if enabled, the type of data replication.</p>"""
    recovery_snapshot_time: NotRequired["capo_workspaces.types.timestamp.Timestamp"]
    """<p>The date and time at which the last successful snapshot was taken of the primary WorkSpace used for replicating data.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StandbyWorkspacesProperties:
    out: StandbyWorkspacesProperties = {}  # type: ignore[typeddict-item]
    if data.get("StandbyWorkspaceId") is not None:
        out["standby_workspace_id"] = data["StandbyWorkspaceId"]
    if data.get("DataReplication") is not None:
        import capo_workspaces.types.data_replication

        out["data_replication"] = (
            capo_workspaces.types.data_replication._deserialize_aws_json_1_1(
                data["DataReplication"]
            )
        )
    if data.get("RecoverySnapshotTime") is not None:
        import capo_workspaces.types.timestamp

        out["recovery_snapshot_time"] = (
            capo_workspaces.types.timestamp._deserialize_aws_json_1_1(
                data["RecoverySnapshotTime"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> StandbyWorkspacesProperties:
    out: StandbyWorkspacesProperties = {}  # type: ignore[typeddict-item]
    if data.get("StandbyWorkspaceId") is not None:
        out["standby_workspace_id"] = data["StandbyWorkspaceId"]
    if data.get("DataReplication") is not None:
        import capo_workspaces.types.data_replication

        out["data_replication"] = (
            capo_workspaces.types.data_replication._deserialize_cbor(
                data["DataReplication"]
            )
        )
    if data.get("RecoverySnapshotTime") is not None:
        import capo_workspaces.types.timestamp

        out["recovery_snapshot_time"] = (
            capo_workspaces.types.timestamp._deserialize_cbor(
                data["RecoverySnapshotTime"]
            )
        )
    return out
