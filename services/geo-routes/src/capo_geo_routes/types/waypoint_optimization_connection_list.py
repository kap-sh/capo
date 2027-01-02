"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationConnectionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.waypoint_optimization_connection

WaypointOptimizationConnectionList: TypeAlias = list[
    "capo_geo_routes.types.waypoint_optimization_connection.WaypointOptimizationConnection"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WaypointOptimizationConnectionList:
    import capo_geo_routes.types.waypoint_optimization_connection

    out: WaypointOptimizationConnectionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.waypoint_optimization_connection._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: WaypointOptimizationConnectionList) -> list[Any]:
    import capo_geo_routes.types.waypoint_optimization_connection

    return [
        capo_geo_routes.types.waypoint_optimization_connection._redact_sensitive(item)
        for item in value
    ]
