"""Generated from Smithy shape ``com.amazonaws.lakeformation#PermissionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.permission

PermissionList: TypeAlias = list["capo_lakeformation.types.permission.Permission"]


# --- restJson1 ser/de ---
def _serialize_json(value: PermissionList) -> list:
    import capo_lakeformation.types.permission

    out: list = []
    for item in value:
        out.append(capo_lakeformation.types.permission._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PermissionList:
    import capo_lakeformation.types.permission

    out: PermissionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.permission._deserialize_json(item))
    return out
