"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceImageIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_image_id

WorkspaceImageIdList: TypeAlias = list[
    "capo_workspaces.types.workspace_image_id.WorkspaceImageId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WorkspaceImageIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WorkspaceImageIdList) -> list:
    return list(value)
