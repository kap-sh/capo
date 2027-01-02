"""Generated from Smithy shape ``com.amazonaws.workspaces#DisassociateWorkspaceApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.work_space_application_id
    import capo_workspaces.types.workspace_id


class DisassociateWorkspaceApplicationRequest(TypedDict, closed=True):
    workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId"
    """<p>The identifier of the WorkSpace.</p>"""
    application_id: (
        "capo_workspaces.types.work_space_application_id.WorkSpaceApplicationId"
    )
    """<p>The identifier of the application.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateWorkspaceApplicationRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    out["ApplicationId"] = value["application_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DisassociateWorkspaceApplicationRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    out["ApplicationId"] = value["application_id"]
    return out
