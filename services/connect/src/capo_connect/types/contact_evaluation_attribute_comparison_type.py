"""Generated from Smithy shape ``com.amazonaws.connect#ContactEvaluationAttributeComparisonType``."""

from typing import Literal, TypeAlias

ContactEvaluationAttributeComparisonType: TypeAlias = Literal["EXACT",]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactEvaluationAttributeComparisonType) -> str:
    return value
