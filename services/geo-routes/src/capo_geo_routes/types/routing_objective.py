"""Generated from Smithy shape ``com.amazonaws.georoutes#RoutingObjective``."""

from typing import Literal, TypeAlias

RoutingObjective: TypeAlias = Literal[
    "FastestRoute",
    "ShortestRoute",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RoutingObjective) -> str:
    return value
