"""Generated from Smithy shape ``com.amazonaws.quicksight#BorderStyle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.boolean
    import capo_quicksight.types.color
    import capo_quicksight.types.width


class BorderStyle(TypedDict, closed=True):
    color: NotRequired["capo_quicksight.types.color.Color"]
    """<p>The option to add color for tile borders for visuals.</p>"""
    show: NotRequired["capo_quicksight.types.boolean.Boolean"]
    """<p>The option to enable display of borders for visuals.</p>"""
    width: NotRequired["capo_quicksight.types.width.Width"]
    """<p>The option to set the width of tile borders for visuals.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BorderStyle) -> dict:
    out: dict = {}
    if "color" in value:
        out["Color"] = value["color"]
    if "show" in value:
        out["Show"] = value["show"]
    if "width" in value:
        out["Width"] = value["width"]
    return out


def _deserialize_json(data: dict) -> BorderStyle:
    out: BorderStyle = {}  # type: ignore[typeddict-item]
    if data.get("Color") is not None:
        out["color"] = data["Color"]
    if data.get("Show") is not None:
        out["show"] = data["Show"]
    if data.get("Width") is not None:
        out["width"] = data["Width"]
    return out
