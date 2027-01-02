"""Generated from Smithy shape ``com.amazonaws.finspacedata#ApplicationPermissionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace_data.types.application_permission

ApplicationPermissionList: TypeAlias = list[
    "capo_finspace_data.types.application_permission.ApplicationPermission"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ApplicationPermissionList) -> list:
    import capo_finspace_data.types.application_permission

    out: list = []
    for item in value:
        out.append(
            capo_finspace_data.types.application_permission._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> ApplicationPermissionList:
    import capo_finspace_data.types.application_permission

    out: ApplicationPermissionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_finspace_data.types.application_permission._deserialize_json(item)
        )
    return out
