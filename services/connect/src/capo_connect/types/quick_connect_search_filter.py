"""Generated from Smithy shape ``com.amazonaws.connect#QuickConnectSearchFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.control_plane_tag_filter


class QuickConnectSearchFilter(TypedDict, closed=True):
    tag_filter: NotRequired[
        "capo_connect.types.control_plane_tag_filter.ControlPlaneTagFilter"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: QuickConnectSearchFilter) -> dict:
    out: dict = {}
    if "tag_filter" in value:
        import capo_connect.types.control_plane_tag_filter

        out["TagFilter"] = capo_connect.types.control_plane_tag_filter._serialize_json(
            value["tag_filter"]
        )
    return out
