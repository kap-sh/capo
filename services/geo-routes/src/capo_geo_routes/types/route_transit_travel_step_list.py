"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTransitTravelStepList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_transit_travel_step

RouteTransitTravelStepList: TypeAlias = list[
    "capo_geo_routes.types.route_transit_travel_step.RouteTransitTravelStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteTransitTravelStepList:
    import capo_geo_routes.types.route_transit_travel_step

    out: RouteTransitTravelStepList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_transit_travel_step._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RouteTransitTravelStepList) -> list[Any]:
    import capo_geo_routes.types.route_transit_travel_step

    return [
        capo_geo_routes.types.route_transit_travel_step._redact_sensitive(item)
        for item in value
    ]
