"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#BlueprintStageFilter``."""

from typing import Literal, TypeAlias

"""Blueprint Stage filter"""
BlueprintStageFilter: TypeAlias = Literal[
    "DEVELOPMENT",
    "LIVE",
    "ALL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: BlueprintStageFilter) -> str:
    return value
