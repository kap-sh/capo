"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GradualRolloutStatus``."""

from typing import Literal, TypeAlias, cast

GradualRolloutStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "COMPLETED",
    "CANCELLED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> GradualRolloutStatus:
    return cast(GradualRolloutStatus, data)
