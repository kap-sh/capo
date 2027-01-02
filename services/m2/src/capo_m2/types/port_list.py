"""Generated from Smithy shape ``com.amazonaws.m2#PortList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.integer

PortList: TypeAlias = list["capo_m2.types.integer.Integer"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PortList:
    return [item for item in data if item is not None]
