"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTransitIncidentList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_transit_incident

RouteTransitIncidentList: TypeAlias = list[
    "capo_geo_routes.types.route_transit_incident.RouteTransitIncident"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteTransitIncidentList:
    import capo_geo_routes.types.route_transit_incident

    out: RouteTransitIncidentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_transit_incident._deserialize_json(item))
    return out


def _redact_sensitive(value: RouteTransitIncidentList) -> list[Any]:
    import capo_geo_routes.types.route_transit_incident

    return [
        capo_geo_routes.types.route_transit_incident._redact_sensitive(item)
        for item in value
    ]
