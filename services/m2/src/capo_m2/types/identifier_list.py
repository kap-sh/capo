"""Generated from Smithy shape ``com.amazonaws.m2#IdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.identifier

IdentifierList: TypeAlias = list["capo_m2.types.identifier.Identifier"]


# --- restJson1 ser/de ---
def _serialize_json(value: IdentifierList) -> list:
    return list(value)
