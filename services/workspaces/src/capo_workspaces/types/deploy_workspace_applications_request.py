"""Generated from Smithy shape ``com.amazonaws.workspaces#DeployWorkspaceApplicationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.boolean_object
    import capo_workspaces.types.workspace_id


class DeployWorkspaceApplicationsRequest(TypedDict, closed=True):
    workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId"
    """<p>The identifier of the WorkSpace.</p>"""
    force: NotRequired["capo_workspaces.types.boolean_object.BooleanObject"]
    """<p>Indicates whether the force flag is applied for the specified WorkSpace. When the force flag is enabled, it allows previously failed deployments to be retried.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeployWorkspaceApplicationsRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    if "force" in value:
        out["Force"] = value["force"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeployWorkspaceApplicationsRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    if "force" in value:
        out["Force"] = value["force"]
    return out
