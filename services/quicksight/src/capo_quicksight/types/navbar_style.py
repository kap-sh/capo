"""Generated from Smithy shape ``com.amazonaws.quicksight#NavbarStyle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.palette


class NavbarStyle(TypedDict, closed=True):
    global_navbar: NotRequired["capo_quicksight.types.palette.Palette"]
    """<p>The global navigation bar style.</p>"""
    contextual_navbar: NotRequired["capo_quicksight.types.palette.Palette"]
    """<p>The contextual navigation bar style.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NavbarStyle) -> dict:
    out: dict = {}
    if "global_navbar" in value:
        import capo_quicksight.types.palette

        out["GlobalNavbar"] = capo_quicksight.types.palette._serialize_json(
            value["global_navbar"]
        )
    if "contextual_navbar" in value:
        import capo_quicksight.types.palette

        out["ContextualNavbar"] = capo_quicksight.types.palette._serialize_json(
            value["contextual_navbar"]
        )
    return out


def _deserialize_json(data: dict) -> NavbarStyle:
    out: NavbarStyle = {}  # type: ignore[typeddict-item]
    if data.get("GlobalNavbar") is not None:
        import capo_quicksight.types.palette

        out["global_navbar"] = capo_quicksight.types.palette._deserialize_json(
            data["GlobalNavbar"]
        )
    if data.get("ContextualNavbar") is not None:
        import capo_quicksight.types.palette

        out["contextual_navbar"] = capo_quicksight.types.palette._deserialize_json(
            data["ContextualNavbar"]
        )
    return out
