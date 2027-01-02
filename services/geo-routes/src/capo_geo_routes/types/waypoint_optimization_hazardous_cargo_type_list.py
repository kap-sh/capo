"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationHazardousCargoTypeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.waypoint_optimization_hazardous_cargo_type

WaypointOptimizationHazardousCargoTypeList: TypeAlias = list[
    "capo_geo_routes.types.waypoint_optimization_hazardous_cargo_type.WaypointOptimizationHazardousCargoType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WaypointOptimizationHazardousCargoTypeList) -> list:
    import capo_geo_routes.types.waypoint_optimization_hazardous_cargo_type

    out: list = []
    for item in value:
        out.append(
            capo_geo_routes.types.waypoint_optimization_hazardous_cargo_type._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: WaypointOptimizationHazardousCargoTypeList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
