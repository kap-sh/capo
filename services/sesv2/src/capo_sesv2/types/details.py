"""Generated from Smithy shape ``com.amazonaws.sesv2#Details``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.routes_details


class Details(TypedDict, closed=True):
    routes_details: "capo_sesv2.types.routes_details.RoutesDetails"
    """<p>A list of route configuration details. Must contain exactly one route configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Details) -> dict:
    out: dict = {}
    import capo_sesv2.types.routes_details

    out["RoutesDetails"] = capo_sesv2.types.routes_details._serialize_json(
        value["routes_details"]
    )
    return out
