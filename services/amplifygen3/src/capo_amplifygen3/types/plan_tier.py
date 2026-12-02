"""Generated from Smithy shape ``com.amazonaws.amplifygen3#PlanTier``."""

from typing import Literal, TypeAlias, cast

PlanTier: TypeAlias = Literal[
    "BASIC",
    "PRO",
]


# --- restJson1 ser/de ---
def serialize_json(value: PlanTier) -> str:
    return value


def deserialize_json(data: str) -> PlanTier:
    return cast(PlanTier, data)
