"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceImageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_image

WorkspaceImageList: TypeAlias = list[
    "capo_workspaces.types.workspace_image.WorkspaceImage"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WorkspaceImageList:
    import capo_workspaces.types.workspace_image

    out: WorkspaceImageList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_image._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> WorkspaceImageList:
    import capo_workspaces.types.workspace_image

    out: WorkspaceImageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.workspace_image._deserialize_cbor(item))
    return out
