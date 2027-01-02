"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_request

WorkspaceRequestList: TypeAlias = list[
    "capo_workspaces.types.workspace_request.WorkspaceRequest"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WorkspaceRequestList) -> list:
    import capo_workspaces.types.workspace_request

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.workspace_request._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WorkspaceRequestList) -> list:
    import capo_workspaces.types.workspace_request

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.workspace_request._serialize_cbor(item))
    return out
