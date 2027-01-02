"""Generated from Smithy shape ``com.amazonaws.finspacedata#UserByPermissionGroupList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_finspace_data.types.user_by_permission_group

UserByPermissionGroupList: TypeAlias = list[
    "capo_finspace_data.types.user_by_permission_group.UserByPermissionGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserByPermissionGroupList:
    import capo_finspace_data.types.user_by_permission_group

    out: UserByPermissionGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_finspace_data.types.user_by_permission_group._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: UserByPermissionGroupList) -> list[Any]:
    import capo_finspace_data.types.user_by_permission_group

    return [
        capo_finspace_data.types.user_by_permission_group._redact_sensitive(item)
        for item in value
    ]
