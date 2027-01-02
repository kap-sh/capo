"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateWorkspacesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_request_list


class CreateWorkspacesRequest(TypedDict, closed=True):
    workspaces: "capo_workspaces.types.workspace_request_list.WorkspaceRequestList"
    """<p>The WorkSpaces to create. You can specify up to 25 WorkSpaces.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateWorkspacesRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.workspace_request_list

    out["Workspaces"] = (
        capo_workspaces.types.workspace_request_list._serialize_aws_json_1_1(
            value["workspaces"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateWorkspacesRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.workspace_request_list

    out["Workspaces"] = capo_workspaces.types.workspace_request_list._serialize_cbor(
        value["workspaces"]
    )
    return out
