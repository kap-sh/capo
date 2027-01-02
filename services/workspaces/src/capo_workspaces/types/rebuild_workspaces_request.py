"""Generated from Smithy shape ``com.amazonaws.workspaces#RebuildWorkspacesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.rebuild_workspace_requests


class RebuildWorkspacesRequest(TypedDict, closed=True):
    rebuild_workspace_requests: (
        "capo_workspaces.types.rebuild_workspace_requests.RebuildWorkspaceRequests"
    )
    """<p>The WorkSpace to rebuild. You can specify a single WorkSpace.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RebuildWorkspacesRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.rebuild_workspace_requests

    out["RebuildWorkspaceRequests"] = (
        capo_workspaces.types.rebuild_workspace_requests._serialize_aws_json_1_1(
            value["rebuild_workspace_requests"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RebuildWorkspacesRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.rebuild_workspace_requests

    out["RebuildWorkspaceRequests"] = (
        capo_workspaces.types.rebuild_workspace_requests._serialize_cbor(
            value["rebuild_workspace_requests"]
        )
    )
    return out
