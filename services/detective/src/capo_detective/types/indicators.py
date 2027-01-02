"""Generated from Smithy shape ``com.amazonaws.detective#Indicators``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_detective.types.indicator

Indicators: TypeAlias = list["capo_detective.types.indicator.Indicator"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Indicators:
    import capo_detective.types.indicator

    out: Indicators = []
    for item in data:
        if item is None:
            continue
        out.append(capo_detective.types.indicator._deserialize_json(item))
    return out
