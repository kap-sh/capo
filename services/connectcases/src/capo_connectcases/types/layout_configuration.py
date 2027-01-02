"""Generated from Smithy shape ``com.amazonaws.connectcases#LayoutConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.layout_id
    import capo_connectcases.types.layout_name


class LayoutConfiguration(TypedDict, closed=True):
    default_layout: NotRequired["capo_connectcases.types.layout_id.LayoutId"]
    """<p> Unique identifier of a layout. In a request, provide <code>defaultLayout</code> or <code>defaultLayoutName</code>, not both.</p>"""
    default_layout_name: NotRequired["capo_connectcases.types.layout_name.LayoutName"]
    """<p>The name of the default layout. In a request, you can provide <code>defaultLayoutName</code> instead of <code>defaultLayout</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LayoutConfiguration) -> dict:
    out: dict = {}
    if "default_layout" in value:
        out["defaultLayout"] = value["default_layout"]
    if "default_layout_name" in value:
        out["defaultLayoutName"] = value["default_layout_name"]
    return out


def _deserialize_json(data: dict) -> LayoutConfiguration:
    out: LayoutConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("defaultLayout") is not None:
        out["default_layout"] = data["defaultLayout"]
    if data.get("defaultLayoutName") is not None:
        out["default_layout_name"] = data["defaultLayoutName"]
    return out
