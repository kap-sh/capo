"""Generated from Smithy shape ``com.amazonaws.wickr#Unames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.generic_string

Unames: TypeAlias = list["capo_wickr.types.generic_string.GenericString"]


# --- restJson1 ser/de ---
def _serialize_json(value: Unames) -> list:
    return list(value)
