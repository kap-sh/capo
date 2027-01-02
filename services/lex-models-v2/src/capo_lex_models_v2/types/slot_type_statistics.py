"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#SlotTypeStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.count


class SlotTypeStatistics(TypedDict, closed=True):
    discovered_slot_type_count: NotRequired["capo_lex_models_v2.types.count.Count"]
    """<p>The number of recommended slot types associated with the bot recommendation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SlotTypeStatistics:
    out: SlotTypeStatistics = {}  # type: ignore[typeddict-item]
    if data.get("discoveredSlotTypeCount") is not None:
        out["discovered_slot_type_count"] = data["discoveredSlotTypeCount"]
    return out
