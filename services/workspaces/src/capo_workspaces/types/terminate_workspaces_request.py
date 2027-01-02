"""Generated from Smithy shape ``com.amazonaws.workspaces#TerminateWorkspacesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.terminate_workspace_requests


class TerminateWorkspacesRequest(TypedDict, closed=True):
    terminate_workspace_requests: (
        "capo_workspaces.types.terminate_workspace_requests.TerminateWorkspaceRequests"
    )
    """<p>The WorkSpaces to terminate. You can specify up to 25 WorkSpaces.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TerminateWorkspacesRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.terminate_workspace_requests

    out["TerminateWorkspaceRequests"] = (
        capo_workspaces.types.terminate_workspace_requests._serialize_aws_json_1_1(
            value["terminate_workspace_requests"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TerminateWorkspacesRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.terminate_workspace_requests

    out["TerminateWorkspaceRequests"] = (
        capo_workspaces.types.terminate_workspace_requests._serialize_cbor(
            value["terminate_workspace_requests"]
        )
    )
    return out
