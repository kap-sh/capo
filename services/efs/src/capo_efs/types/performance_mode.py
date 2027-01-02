"""Generated from Smithy shape ``com.amazonaws.efs#PerformanceMode``."""

from typing import Literal, TypeAlias, cast

PerformanceMode: TypeAlias = Literal[
    "generalPurpose",
    "maxIO",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PerformanceMode) -> str:
    return value


def _deserialize_json(data: str) -> PerformanceMode:
    return cast(PerformanceMode, data)
