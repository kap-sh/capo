"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#WorkspaceInstanceErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_instances.types.workspace_instance_error

WorkspaceInstanceErrors: TypeAlias = list[
    "capo_workspaces_instances.types.workspace_instance_error.WorkspaceInstanceError"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> WorkspaceInstanceErrors:
    import capo_workspaces_instances.types.workspace_instance_error

    out: WorkspaceInstanceErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_instances.types.workspace_instance_error._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> WorkspaceInstanceErrors:
    import capo_workspaces_instances.types.workspace_instance_error

    out: WorkspaceInstanceErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_instances.types.workspace_instance_error._deserialize_cbor(
                item
            )
        )
    return out
