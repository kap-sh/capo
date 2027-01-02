"""Generated from Smithy shape ``com.amazonaws.inspector2#CisRuleStatus``."""

from typing import Literal, TypeAlias

CisRuleStatus: TypeAlias = Literal[
    "FAILED",
    "PASSED",
    "NOT_EVALUATED",
    "INFORMATIONAL",
    "UNKNOWN",
    "NOT_APPLICABLE",
    "ERROR",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CisRuleStatus) -> str:
    return value
