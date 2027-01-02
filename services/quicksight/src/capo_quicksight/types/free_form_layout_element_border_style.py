"""Generated from Smithy shape ``com.amazonaws.quicksight#FreeFormLayoutElementBorderStyle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.hex_color_with_transparency
    import capo_quicksight.types.visibility
    import capo_quicksight.types.width


class FreeFormLayoutElementBorderStyle(TypedDict, closed=True):
    visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>The border visibility of a free-form layout element.</p>"""
    color: NotRequired[
        "capo_quicksight.types.hex_color_with_transparency.HexColorWithTransparency"
    ]
    """<p>The border color of a free-form layout element.</p>"""
    width: NotRequired["capo_quicksight.types.width.Width"]
    """<p>The border width of a free-form layout element.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FreeFormLayoutElementBorderStyle) -> dict:
    out: dict = {}
    if "visibility" in value:
        import capo_quicksight.types.visibility

        out["Visibility"] = capo_quicksight.types.visibility._serialize_json(
            value["visibility"]
        )
    if "color" in value:
        out["Color"] = value["color"]
    if "width" in value:
        out["Width"] = value["width"]
    return out


def _deserialize_json(data: dict) -> FreeFormLayoutElementBorderStyle:
    out: FreeFormLayoutElementBorderStyle = {}  # type: ignore[typeddict-item]
    if data.get("Visibility") is not None:
        import capo_quicksight.types.visibility

        out["visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["Visibility"]
        )
    if data.get("Color") is not None:
        out["color"] = data["Color"]
    if data.get("Width") is not None:
        out["width"] = data["Width"]
    return out
