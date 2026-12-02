"""Generated from Smithy shape ``com.amazonaws.appmonetization#PlanInclusion``."""

from typing import Literal, TypeAlias, cast

"""Whether to include an optional plan in the recommendation."""
PlanInclusion: TypeAlias = Literal[
    "INCLUDE",
    "EXCLUDE",
]


# --- restJson1 ser/de ---
def serialize_json(value: PlanInclusion) -> str:
    return value


def deserialize_json(data: str) -> PlanInclusion:
    return cast(PlanInclusion, data)
