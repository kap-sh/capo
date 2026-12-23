"""Generated from Smithy shape ``com.amazonaws.workspaces#RestoreWorkspaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.timestamp
    import capo_workspaces.types.workspace_id


class RestoreWorkspaceRequest(TypedDict, closed=True):
    workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId"
    """<p>The identifier of the WorkSpace.</p>"""
    selected_snapshot_timestamp: NotRequired[
        "capo_workspaces.types.timestamp.Timestamp"
    ]
    """<p>The time of the snapshot to restore the WorkSpace from. Use a <code>SnapshotTime</code> value from <code>RestoreSnapshots</code> in the <code>DescribeWorkspaceSnapshots</code> response. If you don't specify a time, WorkSpaces restores the WorkSpace to its last known healthy state.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RestoreWorkspaceRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    if "selected_snapshot_timestamp" in value:
        import capo_workspaces.types.timestamp

        out["SelectedSnapshotTimestamp"] = (
            capo_workspaces.types.timestamp.serialize_aws_json_1_1(
                value["selected_snapshot_timestamp"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> RestoreWorkspaceRequest:
    out: RestoreWorkspaceRequest = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("SelectedSnapshotTimestamp") is not None:
        import capo_workspaces.types.timestamp

        out["selected_snapshot_timestamp"] = (
            capo_workspaces.types.timestamp.deserialize_aws_json_1_1(
                data["SelectedSnapshotTimestamp"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: RestoreWorkspaceRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    if "selected_snapshot_timestamp" in value:
        import capo_workspaces.types.timestamp

        out["SelectedSnapshotTimestamp"] = (
            capo_workspaces.types.timestamp.serialize_cbor(
                value["selected_snapshot_timestamp"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> RestoreWorkspaceRequest:
    out: RestoreWorkspaceRequest = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    else:
        out["workspace_id"] = ""
    if data.get("SelectedSnapshotTimestamp") is not None:
        import capo_workspaces.types.timestamp

        out["selected_snapshot_timestamp"] = (
            capo_workspaces.types.timestamp.deserialize_cbor(
                data["SelectedSnapshotTimestamp"]
            )
        )
    return out
