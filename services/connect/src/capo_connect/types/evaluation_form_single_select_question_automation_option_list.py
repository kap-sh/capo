"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormSingleSelectQuestionAutomationOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_form_single_select_question_automation_option

EvaluationFormSingleSelectQuestionAutomationOptionList: TypeAlias = list[
    "capo_connect.types.evaluation_form_single_select_question_automation_option.EvaluationFormSingleSelectQuestionAutomationOption"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: EvaluationFormSingleSelectQuestionAutomationOptionList,
) -> list:
    import capo_connect.types.evaluation_form_single_select_question_automation_option

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.evaluation_form_single_select_question_automation_option._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(
    data: list,
) -> EvaluationFormSingleSelectQuestionAutomationOptionList:
    import capo_connect.types.evaluation_form_single_select_question_automation_option

    out: EvaluationFormSingleSelectQuestionAutomationOptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.evaluation_form_single_select_question_automation_option._deserialize_json(
                item
            )
        )
    return out
