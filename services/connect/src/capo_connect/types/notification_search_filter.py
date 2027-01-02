"""Generated from Smithy shape ``com.amazonaws.connect#NotificationSearchFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.control_plane_attribute_filter


class NotificationSearchFilter(TypedDict, closed=True):
    attribute_filter: NotRequired[
        "capo_connect.types.control_plane_attribute_filter.ControlPlaneAttributeFilter"
    ]
    """<p>Attribute-based filters to apply to the search results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationSearchFilter) -> dict:
    out: dict = {}
    if "attribute_filter" in value:
        import capo_connect.types.control_plane_attribute_filter

        out["AttributeFilter"] = (
            capo_connect.types.control_plane_attribute_filter._serialize_json(
                value["attribute_filter"]
            )
        )
    return out
