"""Generated from Smithy shape ``com.amazonaws.georoutes#BeforeWaypointsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.waypoint_index

BeforeWaypointsList: TypeAlias = list[
    "capo_geo_routes.types.waypoint_index.WaypointIndex"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BeforeWaypointsList) -> list:
    return list(value)
