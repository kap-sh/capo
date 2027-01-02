"""Generated from Smithy shape ``com.amazonaws.connect#PaletteCanvas``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.theme_string


class PaletteCanvas(TypedDict, closed=True):
    container_background: NotRequired["capo_connect.types.theme_string.ThemeString"]
    """<p>The background color for container elements.</p>"""
    page_background: NotRequired["capo_connect.types.theme_string.ThemeString"]
    """<p>The background color for page elements.</p>"""
    active_background: NotRequired["capo_connect.types.theme_string.ThemeString"]
    """<p>The background color for active elements.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PaletteCanvas) -> dict:
    out: dict = {}
    if "container_background" in value:
        out["ContainerBackground"] = value["container_background"]
    if "page_background" in value:
        out["PageBackground"] = value["page_background"]
    if "active_background" in value:
        out["ActiveBackground"] = value["active_background"]
    return out


def _deserialize_json(data: dict) -> PaletteCanvas:
    out: PaletteCanvas = {}  # type: ignore[typeddict-item]
    if data.get("ContainerBackground") is not None:
        out["container_background"] = data["ContainerBackground"]
    if data.get("PageBackground") is not None:
        out["page_background"] = data["PageBackground"]
    if data.get("ActiveBackground") is not None:
        out["active_background"] = data["ActiveBackground"]
    return out
