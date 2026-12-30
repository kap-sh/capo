"""Generated from Smithy shape ``com.amazonaws.neptunedata#StatisticsAutoGenerationMode``."""

from typing import Literal, TypeAlias

StatisticsAutoGenerationMode: TypeAlias = Literal[
    "disableAutoCompute",
    "enableAutoCompute",
    "refresh",
]


# --- restJson1 ser/de ---
def serialize_json(value: StatisticsAutoGenerationMode) -> str:
    return value
