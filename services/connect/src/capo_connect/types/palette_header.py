"""Generated from Smithy shape ``com.amazonaws.connect#PaletteHeader``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.boolean
    import capo_connect.types.theme_string


class PaletteHeader(TypedDict, closed=True):
    background: NotRequired["capo_connect.types.theme_string.ThemeString"]
    """<p>The background color of the header.</p>"""
    text: NotRequired["capo_connect.types.theme_string.ThemeString"]
    """<p>The text color in the header.</p>"""
    text_hover: NotRequired["capo_connect.types.theme_string.ThemeString"]
    """<p>The text color when hovering over header elements.</p>"""
    invert_actions_colors: "capo_connect.types.boolean.Boolean"
    """<p>Whether to invert the colors of action buttons in the header.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PaletteHeader) -> dict:
    out: dict = {}
    if "background" in value:
        out["Background"] = value["background"]
    if "text" in value:
        out["Text"] = value["text"]
    if "text_hover" in value:
        out["TextHover"] = value["text_hover"]
    out["InvertActionsColors"] = value.get("invert_actions_colors", False)
    return out


def _deserialize_json(data: dict) -> PaletteHeader:
    out: PaletteHeader = {}  # type: ignore[typeddict-item]
    if data.get("Background") is not None:
        out["background"] = data["Background"]
    if data.get("Text") is not None:
        out["text"] = data["Text"]
    if data.get("TextHover") is not None:
        out["text_hover"] = data["TextHover"]
    if data.get("InvertActionsColors") is not None:
        out["invert_actions_colors"] = data["InvertActionsColors"]
    else:
        out["invert_actions_colors"] = False
    return out
