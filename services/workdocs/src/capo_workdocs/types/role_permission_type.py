"""Generated from Smithy shape ``com.amazonaws.workdocs#RolePermissionType``."""

from typing import Literal, TypeAlias, cast

RolePermissionType: TypeAlias = Literal[
    "DIRECT",
    "INHERITED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RolePermissionType:
    return cast(RolePermissionType, data)
