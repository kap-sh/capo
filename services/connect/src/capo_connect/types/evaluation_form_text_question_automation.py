"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormTextQuestionAutomation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.evaluation_form_question_automation_answer_source


class EvaluationFormTextQuestionAutomation(TypedDict, closed=True):
    answer_source: NotRequired[
        "capo_connect.types.evaluation_form_question_automation_answer_source.EvaluationFormQuestionAutomationAnswerSource"
    ]
    """<p>Automation answer source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationFormTextQuestionAutomation) -> dict:
    out: dict = {}
    if "answer_source" in value:
        import capo_connect.types.evaluation_form_question_automation_answer_source

        out["AnswerSource"] = (
            capo_connect.types.evaluation_form_question_automation_answer_source._serialize_json(
                value["answer_source"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EvaluationFormTextQuestionAutomation:
    out: EvaluationFormTextQuestionAutomation = {}  # type: ignore[typeddict-item]
    if data.get("AnswerSource") is not None:
        import capo_connect.types.evaluation_form_question_automation_answer_source

        out["answer_source"] = (
            capo_connect.types.evaluation_form_question_automation_answer_source._deserialize_json(
                data["AnswerSource"]
            )
        )
    return out
