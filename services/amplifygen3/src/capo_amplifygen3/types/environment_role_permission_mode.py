"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentRolePermissionMode``."""

from typing import Literal, TypeAlias, cast

EnvironmentRolePermissionMode: TypeAlias = Literal[
    "SCOPED",
    "FULL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentRolePermissionMode) -> str:
    return value


def _deserialize_json(data: str) -> EnvironmentRolePermissionMode:
    return cast(EnvironmentRolePermissionMode, data)
