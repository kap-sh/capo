"""Generated from Smithy shape ``com.amazonaws.connect#ApplicationPermissions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.permission

ApplicationPermissions: TypeAlias = list["capo_connect.types.permission.Permission"]


# --- restJson1 ser/de ---
def _serialize_json(value: ApplicationPermissions) -> list:
    return list(value)


def _deserialize_json(data: list) -> ApplicationPermissions:
    return [item for item in data if item is not None]
