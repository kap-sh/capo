"""Generated from Smithy shape ``com.amazonaws.mpa#Filters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.filter

Filters: TypeAlias = list["capo_mpa.types.filter.Filter"]


# --- restJson1 ser/de ---
def _serialize_json(value: Filters) -> list:
    import capo_mpa.types.filter

    out: list = []
    for item in value:
        out.append(capo_mpa.types.filter._serialize_json(item))
    return out
