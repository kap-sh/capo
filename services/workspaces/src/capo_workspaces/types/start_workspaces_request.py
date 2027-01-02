"""Generated from Smithy shape ``com.amazonaws.workspaces#StartWorkspacesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.start_workspace_requests


class StartWorkspacesRequest(TypedDict, closed=True):
    start_workspace_requests: (
        "capo_workspaces.types.start_workspace_requests.StartWorkspaceRequests"
    )
    """<p>The WorkSpaces to start. You can specify up to 25 WorkSpaces.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartWorkspacesRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.start_workspace_requests

    out["StartWorkspaceRequests"] = (
        capo_workspaces.types.start_workspace_requests._serialize_aws_json_1_1(
            value["start_workspace_requests"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StartWorkspacesRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.start_workspace_requests

    out["StartWorkspaceRequests"] = (
        capo_workspaces.types.start_workspace_requests._serialize_cbor(
            value["start_workspace_requests"]
        )
    )
    return out
