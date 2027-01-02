"""Generated from Smithy shape ``com.amazonaws.workspaces#BundleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_bundle

BundleList: TypeAlias = list["capo_workspaces.types.workspace_bundle.WorkspaceBundle"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BundleList:
    import capo_workspaces.types.workspace_bundle

    out: BundleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.workspace_bundle._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BundleList:
    import capo_workspaces.types.workspace_bundle

    out: BundleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.workspace_bundle._deserialize_cbor(item))
    return out
