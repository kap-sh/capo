"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationAvoidanceAreaList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.waypoint_optimization_avoidance_area

WaypointOptimizationAvoidanceAreaList: TypeAlias = list[
    "capo_geo_routes.types.waypoint_optimization_avoidance_area.WaypointOptimizationAvoidanceArea"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WaypointOptimizationAvoidanceAreaList) -> list:
    import capo_geo_routes.types.waypoint_optimization_avoidance_area

    out: list = []
    for item in value:
        out.append(
            capo_geo_routes.types.waypoint_optimization_avoidance_area._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: WaypointOptimizationAvoidanceAreaList) -> list[Any]:
    import capo_geo_routes.types.waypoint_optimization_avoidance_area

    return [
        capo_geo_routes.types.waypoint_optimization_avoidance_area._redact_sensitive(
            item
        )
        for item in value
    ]
