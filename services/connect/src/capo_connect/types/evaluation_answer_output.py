"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationAnswerOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.evaluation_answer_data
    import capo_connect.types.evaluation_suggested_answers_list


class EvaluationAnswerOutput(TypedDict, closed=True):
    value: NotRequired["capo_connect.types.evaluation_answer_data.EvaluationAnswerData"]
    """<p>The value for an answer in a contact evaluation.</p>"""
    system_suggested_value: NotRequired[
        "capo_connect.types.evaluation_answer_data.EvaluationAnswerData"
    ]
    """<p>The system suggested value for an answer in a contact evaluation.</p>"""
    suggested_answers: NotRequired[
        "capo_connect.types.evaluation_suggested_answers_list.EvaluationSuggestedAnswersList"
    ]
    """<p>Automation suggested answers for the questions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EvaluationAnswerOutput:
    out: EvaluationAnswerOutput = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        import capo_connect.types.evaluation_answer_data

        out["value"] = capo_connect.types.evaluation_answer_data._deserialize_json(
            data["Value"]
        )
    if data.get("SystemSuggestedValue") is not None:
        import capo_connect.types.evaluation_answer_data

        out["system_suggested_value"] = (
            capo_connect.types.evaluation_answer_data._deserialize_json(
                data["SystemSuggestedValue"]
            )
        )
    if data.get("SuggestedAnswers") is not None:
        import capo_connect.types.evaluation_suggested_answers_list

        out["suggested_answers"] = (
            capo_connect.types.evaluation_suggested_answers_list._deserialize_json(
                data["SuggestedAnswers"]
            )
        )
    return out
