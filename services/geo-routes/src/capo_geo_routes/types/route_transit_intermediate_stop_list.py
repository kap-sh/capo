"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTransitIntermediateStopList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_transit_intermediate_stop

RouteTransitIntermediateStopList: TypeAlias = list[
    "capo_geo_routes.types.route_transit_intermediate_stop.RouteTransitIntermediateStop"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteTransitIntermediateStopList:
    import capo_geo_routes.types.route_transit_intermediate_stop

    out: RouteTransitIntermediateStopList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_transit_intermediate_stop._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: RouteTransitIntermediateStopList) -> list[Any]:
    import capo_geo_routes.types.route_transit_intermediate_stop

    return [
        capo_geo_routes.types.route_transit_intermediate_stop._redact_sensitive(item)
        for item in value
    ]
