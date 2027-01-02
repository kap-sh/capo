"""Generated from Smithy shape ``com.amazonaws.finspacedata#PermissionGroupList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_finspace_data.types.permission_group

PermissionGroupList: TypeAlias = list[
    "capo_finspace_data.types.permission_group.PermissionGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PermissionGroupList:
    import capo_finspace_data.types.permission_group

    out: PermissionGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_finspace_data.types.permission_group._deserialize_json(item))
    return out


def _redact_sensitive(value: PermissionGroupList) -> list[Any]:
    import capo_finspace_data.types.permission_group

    return [
        capo_finspace_data.types.permission_group._redact_sensitive(item)
        for item in value
    ]
