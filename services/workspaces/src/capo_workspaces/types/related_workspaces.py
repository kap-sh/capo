"""Generated from Smithy shape ``com.amazonaws.workspaces#RelatedWorkspaces``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.related_workspace_properties

RelatedWorkspaces: TypeAlias = list[
    "capo_workspaces.types.related_workspace_properties.RelatedWorkspaceProperties"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RelatedWorkspaces:
    import capo_workspaces.types.related_workspace_properties

    out: RelatedWorkspaces = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.related_workspace_properties._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RelatedWorkspaces:
    import capo_workspaces.types.related_workspace_properties

    out: RelatedWorkspaces = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.related_workspace_properties._deserialize_cbor(item)
        )
    return out
