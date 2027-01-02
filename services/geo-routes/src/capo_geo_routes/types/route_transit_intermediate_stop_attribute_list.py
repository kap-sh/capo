"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTransitIntermediateStopAttributeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_transit_intermediate_stop_attribute

RouteTransitIntermediateStopAttributeList: TypeAlias = list[
    "capo_geo_routes.types.route_transit_intermediate_stop_attribute.RouteTransitIntermediateStopAttribute"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteTransitIntermediateStopAttributeList:
    import capo_geo_routes.types.route_transit_intermediate_stop_attribute

    out: RouteTransitIntermediateStopAttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_transit_intermediate_stop_attribute._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: RouteTransitIntermediateStopAttributeList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
