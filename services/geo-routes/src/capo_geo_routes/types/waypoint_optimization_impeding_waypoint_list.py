"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationImpedingWaypointList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.waypoint_optimization_impeding_waypoint

WaypointOptimizationImpedingWaypointList: TypeAlias = list[
    "capo_geo_routes.types.waypoint_optimization_impeding_waypoint.WaypointOptimizationImpedingWaypoint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WaypointOptimizationImpedingWaypointList:
    import capo_geo_routes.types.waypoint_optimization_impeding_waypoint

    out: WaypointOptimizationImpedingWaypointList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.waypoint_optimization_impeding_waypoint._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: WaypointOptimizationImpedingWaypointList) -> list[Any]:
    import capo_geo_routes.types.waypoint_optimization_impeding_waypoint

    return [
        capo_geo_routes.types.waypoint_optimization_impeding_waypoint._redact_sensitive(
            item
        )
        for item in value
    ]
