"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateAgentPermissionsRequestGrantPermissionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.resource_permission

UpdateAgentPermissionsRequestGrantPermissionsList: TypeAlias = list[
    "capo_quicksight.types.resource_permission.ResourcePermission"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAgentPermissionsRequestGrantPermissionsList) -> list:
    import capo_quicksight.types.resource_permission

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.resource_permission._serialize_json(item))
    return out
