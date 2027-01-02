"""Generated from Smithy shape ``com.amazonaws.workspaces#StopWorkspacesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.stop_workspace_requests


class StopWorkspacesRequest(TypedDict, closed=True):
    stop_workspace_requests: (
        "capo_workspaces.types.stop_workspace_requests.StopWorkspaceRequests"
    )
    """<p>The WorkSpaces to stop. You can specify up to 25 WorkSpaces.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopWorkspacesRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.stop_workspace_requests

    out["StopWorkspaceRequests"] = (
        capo_workspaces.types.stop_workspace_requests._serialize_aws_json_1_1(
            value["stop_workspace_requests"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StopWorkspacesRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.stop_workspace_requests

    out["StopWorkspaceRequests"] = (
        capo_workspaces.types.stop_workspace_requests._serialize_cbor(
            value["stop_workspace_requests"]
        )
    )
    return out
