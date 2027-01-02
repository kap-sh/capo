"""Generated from Smithy shape ``com.amazonaws.workspaces#StartWorkspaceRequests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.start_request

StartWorkspaceRequests: TypeAlias = list[
    "capo_workspaces.types.start_request.StartRequest"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartWorkspaceRequests) -> list:
    import capo_workspaces.types.start_request

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.start_request._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StartWorkspaceRequests) -> list:
    import capo_workspaces.types.start_request

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.start_request._serialize_cbor(item))
    return out
