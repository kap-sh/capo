"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#WorkspaceInstances``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_instances.types.workspace_instance

WorkspaceInstances: TypeAlias = list[
    "capo_workspaces_instances.types.workspace_instance.WorkspaceInstance"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> WorkspaceInstances:
    import capo_workspaces_instances.types.workspace_instance

    out: WorkspaceInstances = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_instances.types.workspace_instance._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> WorkspaceInstances:
    import capo_workspaces_instances.types.workspace_instance

    out: WorkspaceInstances = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_instances.types.workspace_instance._deserialize_cbor(item)
        )
    return out
