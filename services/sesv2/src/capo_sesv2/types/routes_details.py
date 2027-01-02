"""Generated from Smithy shape ``com.amazonaws.sesv2#RoutesDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.route_details

RoutesDetails: TypeAlias = list["capo_sesv2.types.route_details.RouteDetails"]


# --- restJson1 ser/de ---
def _serialize_json(value: RoutesDetails) -> list:
    import capo_sesv2.types.route_details

    out: list = []
    for item in value:
        out.append(capo_sesv2.types.route_details._serialize_json(item))
    return out
