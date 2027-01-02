"""Generated from Smithy shape ``com.amazonaws.connect#SubmitAutoEvaluationActionDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.auto_evaluation_participant_selection
    import capo_connect.types.evaluation_form_id


class SubmitAutoEvaluationActionDefinition(TypedDict, closed=True):
    evaluation_form_id: "capo_connect.types.evaluation_form_id.EvaluationFormId"
    """<p>The identifier of the auto-evaluation enabled form.</p>"""
    participant_selection: NotRequired[
        "capo_connect.types.auto_evaluation_participant_selection.AutoEvaluationParticipantSelection"
    ]
    """<p>The automated participants in the contact to evaluate. Amazon Connect submits one evaluation for each selected participant. This field is required when <code>TriggerEventSource</code> is <code>OnAIAgentLogAvailable</code>, and is not supported for any other event source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SubmitAutoEvaluationActionDefinition) -> dict:
    out: dict = {}
    out["EvaluationFormId"] = value["evaluation_form_id"]
    if "participant_selection" in value:
        import capo_connect.types.auto_evaluation_participant_selection

        out["ParticipantSelection"] = (
            capo_connect.types.auto_evaluation_participant_selection._serialize_json(
                value["participant_selection"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SubmitAutoEvaluationActionDefinition:
    out: SubmitAutoEvaluationActionDefinition = {}  # type: ignore[typeddict-item]
    if data.get("EvaluationFormId") is not None:
        out["evaluation_form_id"] = data["EvaluationFormId"]
    else:
        out["evaluation_form_id"] = ""
    if data.get("ParticipantSelection") is not None:
        import capo_connect.types.auto_evaluation_participant_selection

        out["participant_selection"] = (
            capo_connect.types.auto_evaluation_participant_selection._deserialize_json(
                data["ParticipantSelection"]
            )
        )
    return out
