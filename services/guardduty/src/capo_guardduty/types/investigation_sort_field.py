"""Generated from Smithy shape ``com.amazonaws.guardduty#InvestigationSortField``."""

from typing import Literal, TypeAlias

InvestigationSortField: TypeAlias = Literal[
    "START_TIME",
    "END_TIME",
    "STATUS",
    "RISK_LEVEL",
    "CONFIDENCE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InvestigationSortField) -> str:
    return value
