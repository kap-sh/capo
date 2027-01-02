"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationFailedConstraintList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.waypoint_optimization_failed_constraint

WaypointOptimizationFailedConstraintList: TypeAlias = list[
    "capo_geo_routes.types.waypoint_optimization_failed_constraint.WaypointOptimizationFailedConstraint"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WaypointOptimizationFailedConstraintList:
    import capo_geo_routes.types.waypoint_optimization_failed_constraint

    out: WaypointOptimizationFailedConstraintList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.waypoint_optimization_failed_constraint._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: WaypointOptimizationFailedConstraintList) -> list[Any]:
    import capo_geo_routes.types.waypoint_optimization_failed_constraint

    return [
        capo_geo_routes.types.waypoint_optimization_failed_constraint._redact_sensitive(
            item
        )
        for item in value
    ]
