"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#DataAutomationProjectStageFilter``."""

from typing import Literal, TypeAlias

"""Project Stage filter"""
DataAutomationProjectStageFilter: TypeAlias = Literal[
    "DEVELOPMENT",
    "LIVE",
    "ALL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataAutomationProjectStageFilter) -> str:
    return value
