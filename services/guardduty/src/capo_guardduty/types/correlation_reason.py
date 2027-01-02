"""Generated from Smithy shape ``com.amazonaws.guardduty#CorrelationReason``."""

from typing import Literal, TypeAlias, cast

CorrelationReason: TypeAlias = Literal[
    "HIGH_SEVERITY",
    "SAME_RESOURCE",
    "SAME_BEHAVIOR",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CorrelationReason:
    return cast(CorrelationReason, data)
