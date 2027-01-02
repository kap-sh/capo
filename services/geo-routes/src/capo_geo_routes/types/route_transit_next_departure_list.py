"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTransitNextDepartureList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_transit_next_departure

RouteTransitNextDepartureList: TypeAlias = list[
    "capo_geo_routes.types.route_transit_next_departure.RouteTransitNextDeparture"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteTransitNextDepartureList:
    import capo_geo_routes.types.route_transit_next_departure

    out: RouteTransitNextDepartureList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_transit_next_departure._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RouteTransitNextDepartureList) -> list[Any]:
    import capo_geo_routes.types.route_transit_next_departure

    return [
        capo_geo_routes.types.route_transit_next_departure._redact_sensitive(item)
        for item in value
    ]
