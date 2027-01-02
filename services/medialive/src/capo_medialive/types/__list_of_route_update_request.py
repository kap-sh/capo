"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfRouteUpdateRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.route_update_request

__listOfRouteUpdateRequest: TypeAlias = list[
    "capo_medialive.types.route_update_request.RouteUpdateRequest"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfRouteUpdateRequest) -> list:
    import capo_medialive.types.route_update_request

    out: list = []
    for item in value:
        out.append(capo_medialive.types.route_update_request._serialize_json(item))
    return out
