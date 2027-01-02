"""Generated from Smithy shape ``com.amazonaws.georoutes#RoutePedestrianSpanList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_pedestrian_span

RoutePedestrianSpanList: TypeAlias = list[
    "capo_geo_routes.types.route_pedestrian_span.RoutePedestrianSpan"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoutePedestrianSpanList:
    import capo_geo_routes.types.route_pedestrian_span

    out: RoutePedestrianSpanList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_pedestrian_span._deserialize_json(item))
    return out


def _redact_sensitive(value: RoutePedestrianSpanList) -> list[Any]:
    import capo_geo_routes.types.route_pedestrian_span

    return [
        capo_geo_routes.types.route_pedestrian_span._redact_sensitive(item)
        for item in value
    ]
