"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormMultiSelectQuestionDisplayMode``."""

from typing import Literal, TypeAlias, cast

EvaluationFormMultiSelectQuestionDisplayMode: TypeAlias = Literal[
    "DROPDOWN",
    "CHECKBOX",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationFormMultiSelectQuestionDisplayMode) -> str:
    return value


def _deserialize_json(data: str) -> EvaluationFormMultiSelectQuestionDisplayMode:
    return cast(EvaluationFormMultiSelectQuestionDisplayMode, data)
