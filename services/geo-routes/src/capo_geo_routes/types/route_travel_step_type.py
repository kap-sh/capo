"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTravelStepType``."""

from typing import Literal, TypeAlias

RouteTravelStepType: TypeAlias = Literal[
    "Default",
    "TurnByTurn",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteTravelStepType) -> str:
    return value
