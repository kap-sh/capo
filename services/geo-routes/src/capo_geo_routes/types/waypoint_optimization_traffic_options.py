"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationTrafficOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.traffic_usage


class WaypointOptimizationTrafficOptions(TypedDict, closed=True):
    usage: NotRequired["capo_geo_routes.types.traffic_usage.TrafficUsage"]
    """<p>Determines if traffic should be used or ignored while calculating the route.</p> <p>Default value: <code>UseTrafficData</code> </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WaypointOptimizationTrafficOptions) -> dict:
    out: dict = {}
    if "usage" in value:
        import capo_geo_routes.types.traffic_usage

        out["Usage"] = capo_geo_routes.types.traffic_usage._serialize_json(
            value["usage"]
        )
    return out
