"""Generated from Smithy shape ``com.amazonaws.quicksight#CustomPermissionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.custom_permissions

CustomPermissionsList: TypeAlias = list[
    "capo_quicksight.types.custom_permissions.CustomPermissions"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CustomPermissionsList:
    import capo_quicksight.types.custom_permissions

    out: CustomPermissionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.custom_permissions._deserialize_json(item))
    return out
