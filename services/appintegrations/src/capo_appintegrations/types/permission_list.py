"""Generated from Smithy shape ``com.amazonaws.appintegrations#PermissionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.permission

PermissionList: TypeAlias = list["capo_appintegrations.types.permission.Permission"]


# --- restJson1 ser/de ---
def _serialize_json(value: PermissionList) -> list:
    return list(value)


def _deserialize_json(data: list) -> PermissionList:
    return [item for item in data if item is not None]
