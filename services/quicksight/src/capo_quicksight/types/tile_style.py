"""Generated from Smithy shape ``com.amazonaws.quicksight#TileStyle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.border_radius
    import capo_quicksight.types.border_style
    import capo_quicksight.types.color
    import capo_quicksight.types.padding


class TileStyle(TypedDict, closed=True):
    background_color: NotRequired["capo_quicksight.types.color.Color"]
    """<p>The background color of a tile.</p>"""
    border: NotRequired["capo_quicksight.types.border_style.BorderStyle"]
    """<p>The border around a tile.</p>"""
    border_radius: NotRequired["capo_quicksight.types.border_radius.BorderRadius"]
    """<p>The border radius of a tile.</p>"""
    padding: NotRequired["capo_quicksight.types.padding.Padding"]
    """<p>The padding of a tile.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TileStyle) -> dict:
    out: dict = {}
    if "background_color" in value:
        out["BackgroundColor"] = value["background_color"]
    if "border" in value:
        import capo_quicksight.types.border_style

        out["Border"] = capo_quicksight.types.border_style._serialize_json(
            value["border"]
        )
    if "border_radius" in value:
        out["BorderRadius"] = value["border_radius"]
    if "padding" in value:
        out["Padding"] = value["padding"]
    return out


def _deserialize_json(data: dict) -> TileStyle:
    out: TileStyle = {}  # type: ignore[typeddict-item]
    if data.get("BackgroundColor") is not None:
        out["background_color"] = data["BackgroundColor"]
    if data.get("Border") is not None:
        import capo_quicksight.types.border_style

        out["border"] = capo_quicksight.types.border_style._deserialize_json(
            data["Border"]
        )
    if data.get("BorderRadius") is not None:
        out["border_radius"] = data["BorderRadius"]
    if data.get("Padding") is not None:
        out["padding"] = data["Padding"]
    return out
