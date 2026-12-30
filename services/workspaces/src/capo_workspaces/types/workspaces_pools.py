"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspacesPools``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.workspaces_pool

WorkspacesPools: TypeAlias = list[
    "capo_workspaces.types.workspaces_pool.WorkspacesPool"
]


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: list) -> WorkspacesPools:
    import capo_workspaces.types.workspaces_pool

    out: WorkspacesPools = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.workspaces_pool.deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: list) -> WorkspacesPools:
    import capo_workspaces.types.workspaces_pool

    out: WorkspacesPools = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.workspaces_pool.deserialize_cbor(item))
    return out
