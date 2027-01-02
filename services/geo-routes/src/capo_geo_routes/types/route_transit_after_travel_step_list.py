"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTransitAfterTravelStepList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_transit_after_travel_step

RouteTransitAfterTravelStepList: TypeAlias = list[
    "capo_geo_routes.types.route_transit_after_travel_step.RouteTransitAfterTravelStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteTransitAfterTravelStepList:
    import capo_geo_routes.types.route_transit_after_travel_step

    out: RouteTransitAfterTravelStepList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_transit_after_travel_step._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: RouteTransitAfterTravelStepList) -> list[Any]:
    import capo_geo_routes.types.route_transit_after_travel_step

    return [
        capo_geo_routes.types.route_transit_after_travel_step._redact_sensitive(item)
        for item in value
    ]
