"""Generated from Smithy shape ``com.amazonaws.connect#Groupings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.grouping

Groupings: TypeAlias = list["capo_connect.types.grouping.Grouping"]


# --- restJson1 ser/de ---
def serialize_json(value: Groupings) -> list:
    import capo_connect.types.grouping

    out: list = []
    for item in value:
        out.append(capo_connect.types.grouping.serialize_json(item))
    return out
