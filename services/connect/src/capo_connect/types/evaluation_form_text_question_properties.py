"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormTextQuestionProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.evaluation_form_text_question_automation


class EvaluationFormTextQuestionProperties(TypedDict, closed=True):
    automation: NotRequired[
        "capo_connect.types.evaluation_form_text_question_automation.EvaluationFormTextQuestionAutomation"
    ]
    """<p>The automation properties of the text question.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationFormTextQuestionProperties) -> dict:
    out: dict = {}
    if "automation" in value:
        import capo_connect.types.evaluation_form_text_question_automation

        out["Automation"] = (
            capo_connect.types.evaluation_form_text_question_automation._serialize_json(
                value["automation"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EvaluationFormTextQuestionProperties:
    out: EvaluationFormTextQuestionProperties = {}  # type: ignore[typeddict-item]
    if data.get("Automation") is not None:
        import capo_connect.types.evaluation_form_text_question_automation

        out["automation"] = (
            capo_connect.types.evaluation_form_text_question_automation._deserialize_json(
                data["Automation"]
            )
        )
    return out
