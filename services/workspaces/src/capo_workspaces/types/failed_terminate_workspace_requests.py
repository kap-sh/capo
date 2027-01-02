"""Generated from Smithy shape ``com.amazonaws.workspaces#FailedTerminateWorkspaceRequests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.failed_workspace_change_request

FailedTerminateWorkspaceRequests: TypeAlias = list[
    "capo_workspaces.types.failed_workspace_change_request.FailedWorkspaceChangeRequest"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FailedTerminateWorkspaceRequests:
    import capo_workspaces.types.failed_workspace_change_request

    out: FailedTerminateWorkspaceRequests = []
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
def _deserialize_cbor(data: list) -> FailedTerminateWorkspaceRequests:
    import capo_workspaces.types.failed_workspace_change_request

    out: FailedTerminateWorkspaceRequests = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.failed_workspace_change_request._deserialize_cbor(
                item
            )
        )
    return out
