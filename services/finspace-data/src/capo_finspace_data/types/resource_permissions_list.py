"""Generated from Smithy shape ``com.amazonaws.finspacedata#ResourcePermissionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace_data.types.resource_permission

ResourcePermissionsList: TypeAlias = list[
    "capo_finspace_data.types.resource_permission.ResourcePermission"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourcePermissionsList) -> list:
    import capo_finspace_data.types.resource_permission

    out: list = []
    for item in value:
        out.append(capo_finspace_data.types.resource_permission._serialize_json(item))
    return out
