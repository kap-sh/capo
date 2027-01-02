"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ModulePermissionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.module_permission

ModulePermissionList: TypeAlias = list[
    "capo_rtbfabric.types.module_permission.ModulePermission"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ModulePermissionList:
    import capo_rtbfabric.types.module_permission

    out: ModulePermissionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rtbfabric.types.module_permission._deserialize_json(item))
    return out
