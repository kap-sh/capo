"""Generated from Smithy shape ``com.amazonaws.quicksight#FontWeight``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.font_weight_name


class FontWeight(TypedDict, closed=True):
    name: NotRequired["capo_quicksight.types.font_weight_name.FontWeightName"]
    """<p>The lexical name for the level of boldness of the text display.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FontWeight) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_quicksight.types.font_weight_name

        out["Name"] = capo_quicksight.types.font_weight_name._serialize_json(
            value["name"]
        )
    return out


def _deserialize_json(data: dict) -> FontWeight:
    out: FontWeight = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        import capo_quicksight.types.font_weight_name

        out["name"] = capo_quicksight.types.font_weight_name._deserialize_json(
            data["Name"]
        )
    return out
