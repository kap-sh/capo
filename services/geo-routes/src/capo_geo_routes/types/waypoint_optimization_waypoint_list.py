"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationWaypointList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.waypoint_optimization_waypoint

WaypointOptimizationWaypointList: TypeAlias = list[
    "capo_geo_routes.types.waypoint_optimization_waypoint.WaypointOptimizationWaypoint"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WaypointOptimizationWaypointList) -> list:
    import capo_geo_routes.types.waypoint_optimization_waypoint

    out: list = []
    for item in value:
        out.append(
            capo_geo_routes.types.waypoint_optimization_waypoint._serialize_json(item)
        )
    return out


def _redact_sensitive(value: WaypointOptimizationWaypointList) -> list[Any]:
    import capo_geo_routes.types.waypoint_optimization_waypoint

    return [
        capo_geo_routes.types.waypoint_optimization_waypoint._redact_sensitive(item)
        for item in value
    ]
