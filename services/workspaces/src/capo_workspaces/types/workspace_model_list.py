"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceModelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_model

WorkspaceModelList: TypeAlias = list[
    "capo_workspaces.types.workspace_model.WorkspaceModel"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WorkspaceModelList:
    import capo_workspaces.types.workspace_model

    out: WorkspaceModelList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_model._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> WorkspaceModelList:
    import capo_workspaces.types.workspace_model

    out: WorkspaceModelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.workspace_model._deserialize_cbor(item))
    return out
