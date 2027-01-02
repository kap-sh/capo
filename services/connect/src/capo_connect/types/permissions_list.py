"""Generated from Smithy shape ``com.amazonaws.connect#PermissionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.security_profile_permission

PermissionsList: TypeAlias = list[
    "capo_connect.types.security_profile_permission.SecurityProfilePermission"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PermissionsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> PermissionsList:
    return [item for item in data if item is not None]
