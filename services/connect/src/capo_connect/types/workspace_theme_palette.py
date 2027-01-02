"""Generated from Smithy shape ``com.amazonaws.connect#WorkspaceThemePalette``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.palette_canvas
    import capo_connect.types.palette_header
    import capo_connect.types.palette_navigation
    import capo_connect.types.palette_primary


class WorkspaceThemePalette(TypedDict, closed=True):
    header: NotRequired["capo_connect.types.palette_header.PaletteHeader"]
    """<p>The color configuration for the header area.</p>"""
    navigation: NotRequired["capo_connect.types.palette_navigation.PaletteNavigation"]
    """<p>The color configuration for the navigation area.</p>"""
    canvas: NotRequired["capo_connect.types.palette_canvas.PaletteCanvas"]
    """<p>The color configuration for the canvas area.</p>"""
    primary: NotRequired["capo_connect.types.palette_primary.PalettePrimary"]
    """<p>The primary color configuration used throughout the workspace.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WorkspaceThemePalette) -> dict:
    out: dict = {}
    if "header" in value:
        import capo_connect.types.palette_header

        out["Header"] = capo_connect.types.palette_header._serialize_json(
            value["header"]
        )
    if "navigation" in value:
        import capo_connect.types.palette_navigation

        out["Navigation"] = capo_connect.types.palette_navigation._serialize_json(
            value["navigation"]
        )
    if "canvas" in value:
        import capo_connect.types.palette_canvas

        out["Canvas"] = capo_connect.types.palette_canvas._serialize_json(
            value["canvas"]
        )
    if "primary" in value:
        import capo_connect.types.palette_primary

        out["Primary"] = capo_connect.types.palette_primary._serialize_json(
            value["primary"]
        )
    return out


def _deserialize_json(data: dict) -> WorkspaceThemePalette:
    out: WorkspaceThemePalette = {}  # type: ignore[typeddict-item]
    if data.get("Header") is not None:
        import capo_connect.types.palette_header

        out["header"] = capo_connect.types.palette_header._deserialize_json(
            data["Header"]
        )
    if data.get("Navigation") is not None:
        import capo_connect.types.palette_navigation

        out["navigation"] = capo_connect.types.palette_navigation._deserialize_json(
            data["Navigation"]
        )
    if data.get("Canvas") is not None:
        import capo_connect.types.palette_canvas

        out["canvas"] = capo_connect.types.palette_canvas._deserialize_json(
            data["Canvas"]
        )
    if data.get("Primary") is not None:
        import capo_connect.types.palette_primary

        out["primary"] = capo_connect.types.palette_primary._deserialize_json(
            data["Primary"]
        )
    return out
