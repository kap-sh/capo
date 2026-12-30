"""Generated from Smithy shape ``com.amazonaws.xray#InsightStateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.insight_state

InsightStateList: TypeAlias = list["capo_xray.types.insight_state.InsightState"]


# --- restJson1 ser/de ---
def serialize_json(value: InsightStateList) -> list:
    import capo_xray.types.insight_state

    out: list = []
    for item in value:
        out.append(capo_xray.types.insight_state.serialize_json(item))
    return out
