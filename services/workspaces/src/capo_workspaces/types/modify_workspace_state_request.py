"""Generated from Smithy shape ``com.amazonaws.workspaces#ModifyWorkspaceStateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.target_workspace_state
    import capo_workspaces.types.workspace_id


class ModifyWorkspaceStateRequest(TypedDict, closed=True):
    workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId"
    """<p>The identifier of the WorkSpace.</p>"""
    workspace_state: "capo_workspaces.types.target_workspace_state.TargetWorkspaceState"
    """<p>The WorkSpace state.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModifyWorkspaceStateRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    import capo_workspaces.types.target_workspace_state

    out["WorkspaceState"] = (
        capo_workspaces.types.target_workspace_state._serialize_aws_json_1_1(
            value["workspace_state"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ModifyWorkspaceStateRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    import capo_workspaces.types.target_workspace_state

    out["WorkspaceState"] = (
        capo_workspaces.types.target_workspace_state._serialize_cbor(
            value["workspace_state"]
        )
    )
    return out
