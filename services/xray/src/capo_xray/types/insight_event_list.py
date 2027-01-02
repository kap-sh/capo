"""Generated from Smithy shape ``com.amazonaws.xray#InsightEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.insight_event

InsightEventList: TypeAlias = list["capo_xray.types.insight_event.InsightEvent"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InsightEventList:
    import capo_xray.types.insight_event

    out: InsightEventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.insight_event._deserialize_json(item))
    return out
