"""Generated from Smithy shape ``com.amazonaws.imagebuilder#RegionFailureStatus``."""

from typing import Literal, TypeAlias, cast

RegionFailureStatus: TypeAlias = Literal[
    "FAILED",
    "CANCELLED",
    "TIMED_OUT",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RegionFailureStatus:
    return cast(RegionFailureStatus, data)
