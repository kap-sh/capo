"""Generated from Smithy shape ``com.amazonaws.quicksight#Slot``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.limited_string


class Slot(TypedDict, closed=True):
    slot_id: NotRequired["capo_quicksight.types.limited_string.LimitedString"]
    """<p>The slot ID of the slot.</p>"""
    visual_id: NotRequired["capo_quicksight.types.limited_string.LimitedString"]
    """<p>The visual ID for the slot.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Slot) -> dict:
    out: dict = {}
    if "slot_id" in value:
        out["SlotId"] = value["slot_id"]
    if "visual_id" in value:
        out["VisualId"] = value["visual_id"]
    return out


def _deserialize_json(data: dict) -> Slot:
    out: Slot = {}  # type: ignore[typeddict-item]
    if data.get("SlotId") is not None:
        out["slot_id"] = data["SlotId"]
    if data.get("VisualId") is not None:
        out["visual_id"] = data["VisualId"]
    return out
