"""Generated from Smithy shape ``com.amazonaws.appmonetization#PlanInclusion``."""

from typing import Literal, TypeAlias

"""Whether to include an optional plan in the recommendation."""
PlanInclusion: TypeAlias = Literal[
    "INCLUDE",
    "EXCLUDE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PlanInclusion) -> str:
    return value
