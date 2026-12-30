"""Generated from Smithy shape ``com.amazonaws.synthetics#CanaryRunState``."""

from typing import Literal, TypeAlias, cast

CanaryRunState: TypeAlias = Literal[
    "RUNNING",
    "PASSED",
    "FAILED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> CanaryRunState:
    return cast(CanaryRunState, data)
