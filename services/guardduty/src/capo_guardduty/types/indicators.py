"""Generated from Smithy shape ``com.amazonaws.guardduty#Indicators``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.indicator

Indicators: TypeAlias = list["capo_guardduty.types.indicator.Indicator"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Indicators:
    import capo_guardduty.types.indicator

    out: Indicators = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.indicator._deserialize_json(item))
    return out
