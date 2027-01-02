"""Generated from Smithy shape ``com.amazonaws.codecatalyst#Filters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecatalyst.types.filter

Filters: TypeAlias = list["capo_codecatalyst.types.filter.Filter"]


# --- restJson1 ser/de ---
def _serialize_json(value: Filters) -> list:
    import capo_codecatalyst.types.filter

    out: list = []
    for item in value:
        out.append(capo_codecatalyst.types.filter._serialize_json(item))
    return out
