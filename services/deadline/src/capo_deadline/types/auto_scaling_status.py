"""Generated from Smithy shape ``com.amazonaws.deadline#AutoScalingStatus``."""

from typing import Literal, TypeAlias, cast

AutoScalingStatus: TypeAlias = Literal[
    "GROWING",
    "STEADY",
    "SHRINKING",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AutoScalingStatus:
    return cast(AutoScalingStatus, data)
