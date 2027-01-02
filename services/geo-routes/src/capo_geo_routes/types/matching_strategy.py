"""Generated from Smithy shape ``com.amazonaws.georoutes#MatchingStrategy``."""

from typing import Literal, TypeAlias

MatchingStrategy: TypeAlias = Literal[
    "MatchAny",
    "MatchMostSignificantRoad",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MatchingStrategy) -> str:
    return value
