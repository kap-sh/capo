"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#GetWorkspaceInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_instances.types.workspace_instance_id


class GetWorkspaceInstanceRequest(TypedDict, closed=True):
    workspace_instance_id: (
        "capo_workspaces_instances.types.workspace_instance_id.WorkspaceInstanceId"
    )
    """<p>Unique identifier of the WorkSpace Instance to retrieve.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetWorkspaceInstanceRequest) -> dict:
    out: dict = {}
    out["WorkspaceInstanceId"] = value["workspace_instance_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetWorkspaceInstanceRequest) -> dict:
    out: dict = {}
    out["WorkspaceInstanceId"] = value["workspace_instance_id"]
    return out
