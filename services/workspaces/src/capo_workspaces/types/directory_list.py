"""Generated from Smithy shape ``com.amazonaws.workspaces#DirectoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_directory

DirectoryList: TypeAlias = list[
    "capo_workspaces.types.workspace_directory.WorkspaceDirectory"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DirectoryList:
    import capo_workspaces.types.workspace_directory

    out: DirectoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_directory._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DirectoryList:
    import capo_workspaces.types.workspace_directory

    out: DirectoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.workspace_directory._deserialize_cbor(item))
    return out
