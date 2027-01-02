"""Generated from Smithy shape ``com.amazonaws.georoutes#TrafficUsage``."""

from typing import Literal, TypeAlias

TrafficUsage: TypeAlias = Literal[
    "IgnoreTrafficData",
    "UseTrafficData",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TrafficUsage) -> str:
    return value
