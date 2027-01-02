"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#BuiltinIntentSlot``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.string


class BuiltinIntentSlot(TypedDict, closed=True):
    name: NotRequired["capo_lex_model_building_service.types.string.String"]
    """<p>A list of the slots defined for the intent.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BuiltinIntentSlot:
    out: BuiltinIntentSlot = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
