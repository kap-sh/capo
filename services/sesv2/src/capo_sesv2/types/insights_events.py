"""Generated from Smithy shape ``com.amazonaws.sesv2#InsightsEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.insights_event

InsightsEvents: TypeAlias = list["capo_sesv2.types.insights_event.InsightsEvent"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InsightsEvents:
    import capo_sesv2.types.insights_event

    out: InsightsEvents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.insights_event._deserialize_json(item))
    return out
