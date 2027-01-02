"""Generated from Smithy shape ``com.amazonaws.inspector2#Ttps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.ttp

Ttps: TypeAlias = list["capo_inspector2.types.ttp.Ttp"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Ttps:
    return [item for item in data if item is not None]
