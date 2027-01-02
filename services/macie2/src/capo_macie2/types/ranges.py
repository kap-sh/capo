"""Generated from Smithy shape ``com.amazonaws.macie2#Ranges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.range

Ranges: TypeAlias = list["capo_macie2.types.range.Range"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Ranges:
    import capo_macie2.types.range

    out: Ranges = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.range._deserialize_json(item))
    return out
