"""Generated from Smithy shape ``com.amazonaws.connectcases#BasicLayout``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.layout_sections


class BasicLayout(TypedDict, closed=True):
    top_panel: NotRequired["capo_connectcases.types.layout_sections.LayoutSections"]
    """<p>This represents sections in a panel of the page layout.</p>"""
    more_info: NotRequired["capo_connectcases.types.layout_sections.LayoutSections"]
    """<p>This represents sections in a tab of the page layout.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BasicLayout) -> dict:
    out: dict = {}
    if "top_panel" in value:
        import capo_connectcases.types.layout_sections

        out["topPanel"] = capo_connectcases.types.layout_sections._serialize_json(
            value["top_panel"]
        )
    if "more_info" in value:
        import capo_connectcases.types.layout_sections

        out["moreInfo"] = capo_connectcases.types.layout_sections._serialize_json(
            value["more_info"]
        )
    return out


def _deserialize_json(data: dict) -> BasicLayout:
    out: BasicLayout = {}  # type: ignore[typeddict-item]
    if data.get("topPanel") is not None:
        import capo_connectcases.types.layout_sections

        out["top_panel"] = capo_connectcases.types.layout_sections._deserialize_json(
            data["topPanel"]
        )
    if data.get("moreInfo") is not None:
        import capo_connectcases.types.layout_sections

        out["more_info"] = capo_connectcases.types.layout_sections._deserialize_json(
            data["moreInfo"]
        )
    return out
