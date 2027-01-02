"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationSequencingObjective``."""

from typing import Literal, TypeAlias

WaypointOptimizationSequencingObjective: TypeAlias = Literal[
    "FastestRoute",
    "ShortestRoute",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WaypointOptimizationSequencingObjective) -> str:
    return value
