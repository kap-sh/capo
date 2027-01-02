"""Generated from Smithy shape ``com.amazonaws.workdocs#PermissionInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.permission_info

PermissionInfoList: TypeAlias = list[
    "capo_workdocs.types.permission_info.PermissionInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PermissionInfoList:
    import capo_workdocs.types.permission_info

    out: PermissionInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workdocs.types.permission_info._deserialize_json(item))
    return out
