"""Generated from Smithy shape ``com.amazonaws.guardduty#InvestigationFilterCriterionKey``."""

from typing import Literal, TypeAlias

InvestigationFilterCriterionKey: TypeAlias = Literal[
    "STATUS",
    "RISK_LEVEL",
    "CONFIDENCE",
    "FINDING_ID",
    "INVESTIGATION_TYPE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InvestigationFilterCriterionKey) -> str:
    return value
