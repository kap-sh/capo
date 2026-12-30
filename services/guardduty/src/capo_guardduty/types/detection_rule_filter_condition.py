"""Generated from Smithy shape ``com.amazonaws.guardduty#DetectionRuleFilterCondition``."""

from typing import Literal, TypeAlias

DetectionRuleFilterCondition: TypeAlias = Literal[
    "EQUALS",
    "CONTAINS",
]


# --- restJson1 ser/de ---
def serialize_json(value: DetectionRuleFilterCondition) -> str:
    return value
