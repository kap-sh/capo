"""Generated from Smithy shape ``com.amazonaws.controlcatalog#ControlAliases``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controlcatalog.types.control_alias

ControlAliases: TypeAlias = list["capo_controlcatalog.types.control_alias.ControlAlias"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ControlAliases:
    return [item for item in data if item is not None]
