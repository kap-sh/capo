"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteWaypointList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_waypoint

RouteWaypointList: TypeAlias = list[
    "capo_geo_routes.types.route_waypoint.RouteWaypoint"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteWaypointList) -> list:
    import capo_geo_routes.types.route_waypoint

    out: list = []
    for item in value:
        out.append(capo_geo_routes.types.route_waypoint._serialize_json(item))
    return out


def _redact_sensitive(value: RouteWaypointList) -> list[Any]:
    import capo_geo_routes.types.route_waypoint

    return [
        capo_geo_routes.types.route_waypoint._redact_sensitive(item) for item in value
    ]
