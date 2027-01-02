"""Generated from Smithy shape ``com.amazonaws.workspaces#TerminateWorkspaceRequests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.terminate_request

TerminateWorkspaceRequests: TypeAlias = list[
    "capo_workspaces.types.terminate_request.TerminateRequest"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TerminateWorkspaceRequests) -> list:
    import capo_workspaces.types.terminate_request

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.terminate_request._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TerminateWorkspaceRequests) -> list:
    import capo_workspaces.types.terminate_request

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.terminate_request._serialize_cbor(item))
    return out
