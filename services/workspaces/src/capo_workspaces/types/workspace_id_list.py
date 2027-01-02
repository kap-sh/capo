"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_id

WorkspaceIdList: TypeAlias = list["capo_workspaces.types.workspace_id.WorkspaceId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WorkspaceIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WorkspaceIdList) -> list:
    return list(value)
