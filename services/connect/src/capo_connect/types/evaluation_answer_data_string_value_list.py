"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationAnswerDataStringValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_answer_data_string_value

EvaluationAnswerDataStringValueList: TypeAlias = list[
    "capo_connect.types.evaluation_answer_data_string_value.EvaluationAnswerDataStringValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationAnswerDataStringValueList) -> list:
    return list(value)


def _deserialize_json(data: list) -> EvaluationAnswerDataStringValueList:
    return [item for item in data if item is not None]
