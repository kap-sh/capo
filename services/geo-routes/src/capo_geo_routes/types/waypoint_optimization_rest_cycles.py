"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationRestCycles``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.waypoint_optimization_rest_cycle_durations


class WaypointOptimizationRestCycles(TypedDict, closed=True):
    long_cycle: "capo_geo_routes.types.waypoint_optimization_rest_cycle_durations.WaypointOptimizationRestCycleDurations"
    """<p>Long cycle for a driver work-rest schedule.</p>"""
    short_cycle: "capo_geo_routes.types.waypoint_optimization_rest_cycle_durations.WaypointOptimizationRestCycleDurations"
    """<p>Short cycle for a driver work-rest schedule</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WaypointOptimizationRestCycles) -> dict:
    out: dict = {}
    import capo_geo_routes.types.waypoint_optimization_rest_cycle_durations

    out["LongCycle"] = (
        capo_geo_routes.types.waypoint_optimization_rest_cycle_durations._serialize_json(
            value["long_cycle"]
        )
    )
    import capo_geo_routes.types.waypoint_optimization_rest_cycle_durations

    out["ShortCycle"] = (
        capo_geo_routes.types.waypoint_optimization_rest_cycle_durations._serialize_json(
            value["short_cycle"]
        )
    )
    return out


def _redact_sensitive(value: WaypointOptimizationRestCycles) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "long_cycle" in value:
        import capo_geo_routes.types.waypoint_optimization_rest_cycle_durations

        out["long_cycle"] = (
            capo_geo_routes.types.waypoint_optimization_rest_cycle_durations._redact_sensitive(
                value["long_cycle"]
            )
        )
    if "short_cycle" in value:
        import capo_geo_routes.types.waypoint_optimization_rest_cycle_durations

        out["short_cycle"] = (
            capo_geo_routes.types.waypoint_optimization_rest_cycle_durations._redact_sensitive(
                value["short_cycle"]
            )
        )
    return out
