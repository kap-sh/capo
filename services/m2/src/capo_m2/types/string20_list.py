"""Generated from Smithy shape ``com.amazonaws.m2#String20List``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.string20

String20List: TypeAlias = list["capo_m2.types.string20.String20"]


# --- restJson1 ser/de ---
def _serialize_json(value: String20List) -> list:
    return list(value)
