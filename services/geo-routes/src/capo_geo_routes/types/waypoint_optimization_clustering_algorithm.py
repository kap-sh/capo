"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationClusteringAlgorithm``."""

from typing import Literal, TypeAlias

WaypointOptimizationClusteringAlgorithm: TypeAlias = Literal[
    "DrivingDistance",
    "TopologySegment",
]


# --- restJson1 ser/de ---
def _serialize_json(value: WaypointOptimizationClusteringAlgorithm) -> str:
    return value
