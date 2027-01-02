"""Generated from Smithy shape ``com.amazonaws.workspaces#FailedRebuildWorkspaceRequests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.failed_workspace_change_request

FailedRebuildWorkspaceRequests: TypeAlias = list[
    "capo_workspaces.types.failed_workspace_change_request.FailedWorkspaceChangeRequest"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FailedRebuildWorkspaceRequests:
    import capo_workspaces.types.failed_workspace_change_request

    out: FailedRebuildWorkspaceRequests = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.failed_workspace_change_request._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> FailedRebuildWorkspaceRequests:
    import capo_workspaces.types.failed_workspace_change_request

    out: FailedRebuildWorkspaceRequests = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.failed_workspace_change_request._deserialize_cbor(
                item
            )
        )
    return out
