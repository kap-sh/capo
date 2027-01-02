"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceModelIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.model_id

WorkspaceModelIdList: TypeAlias = list["capo_workspaces.types.model_id.ModelId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WorkspaceModelIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WorkspaceModelIdList) -> list:
    return list(value)
