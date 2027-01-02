"""Generated from Smithy shape ``com.amazonaws.iot#RoleAliases``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.role_alias

RoleAliases: TypeAlias = list["capo_iot.types.role_alias.RoleAlias"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoleAliases:
    return [item for item in data if item is not None]
