"""Generated from Smithy shape ``com.amazonaws.quicksight#ResourcePermissionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.resource_permission

ResourcePermissionList: TypeAlias = list[
    "capo_quicksight.types.resource_permission.ResourcePermission"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourcePermissionList) -> list:
    import capo_quicksight.types.resource_permission

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.resource_permission._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ResourcePermissionList:
    import capo_quicksight.types.resource_permission

    out: ResourcePermissionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.resource_permission._deserialize_json(item))
    return out
