"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTransitBeforeTravelStepList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_transit_before_travel_step

RouteTransitBeforeTravelStepList: TypeAlias = list[
    "capo_geo_routes.types.route_transit_before_travel_step.RouteTransitBeforeTravelStep"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteTransitBeforeTravelStepList:
    import capo_geo_routes.types.route_transit_before_travel_step

    out: RouteTransitBeforeTravelStepList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_transit_before_travel_step._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: RouteTransitBeforeTravelStepList) -> list[Any]:
    import capo_geo_routes.types.route_transit_before_travel_step

    return [
        capo_geo_routes.types.route_transit_before_travel_step._redact_sensitive(item)
        for item in value
    ]
