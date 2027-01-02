"""Generated from Smithy shape ``com.amazonaws.georoutes#RoutePassThroughWaypointList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_pass_through_waypoint

RoutePassThroughWaypointList: TypeAlias = list[
    "capo_geo_routes.types.route_pass_through_waypoint.RoutePassThroughWaypoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RoutePassThroughWaypointList:
    import capo_geo_routes.types.route_pass_through_waypoint

    out: RoutePassThroughWaypointList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_pass_through_waypoint._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RoutePassThroughWaypointList) -> list[Any]:
    import capo_geo_routes.types.route_pass_through_waypoint

    return [
        capo_geo_routes.types.route_pass_through_waypoint._redact_sensitive(item)
        for item in value
    ]
