"""Generated from Smithy shape ``com.amazonaws.neptunegraph#PlanCacheType``."""

from typing import Literal, TypeAlias

PlanCacheType: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
    "AUTO",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PlanCacheType) -> str:
    return value
