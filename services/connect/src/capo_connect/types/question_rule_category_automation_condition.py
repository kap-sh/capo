"""Generated from Smithy shape ``com.amazonaws.connect#QuestionRuleCategoryAutomationCondition``."""

from typing import Literal, TypeAlias, cast

QuestionRuleCategoryAutomationCondition: TypeAlias = Literal[
    "PRESENT",
    "NOT_PRESENT",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> QuestionRuleCategoryAutomationCondition:
    return cast(QuestionRuleCategoryAutomationCondition, data)
