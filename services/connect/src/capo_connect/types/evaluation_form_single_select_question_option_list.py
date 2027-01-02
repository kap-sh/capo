"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormSingleSelectQuestionOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_form_single_select_question_option

EvaluationFormSingleSelectQuestionOptionList: TypeAlias = list[
    "capo_connect.types.evaluation_form_single_select_question_option.EvaluationFormSingleSelectQuestionOption"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationFormSingleSelectQuestionOptionList) -> list:
    import capo_connect.types.evaluation_form_single_select_question_option

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.evaluation_form_single_select_question_option._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> EvaluationFormSingleSelectQuestionOptionList:
    import capo_connect.types.evaluation_form_single_select_question_option

    out: EvaluationFormSingleSelectQuestionOptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.evaluation_form_single_select_question_option._deserialize_json(
                item
            )
        )
    return out
