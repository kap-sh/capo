"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ModulePermissionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.module_permission

ModulePermissionList: TypeAlias = list[
    "capo_rtbfabric.types.module_permission.ModulePermission"
]


# --- restJson1 ser/de ---
def serialize_json(value: ModulePermissionList) -> list:
    import capo_rtbfabric.types.module_permission

    out: list = []
    for item in value:
        out.append(capo_rtbfabric.types.module_permission.serialize_json(item))
    return out


def deserialize_json(data: list) -> ModulePermissionList:
    import capo_rtbfabric.types.module_permission

    out: ModulePermissionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rtbfabric.types.module_permission.deserialize_json(item))
    return out
