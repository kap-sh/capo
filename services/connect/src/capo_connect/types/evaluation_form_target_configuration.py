"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormTargetConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_interaction_type
    import capo_connect.types.evaluation_form_automated_participant_role


class EvaluationFormTargetConfiguration(TypedDict, closed=True):
    contact_interaction_type: (
        "capo_connect.types.contact_interaction_type.ContactInteractionType"
    )
    """<p>The contact interaction type for this evaluation form.</p>"""
    automated_participant_role: NotRequired[
        "capo_connect.types.evaluation_form_automated_participant_role.EvaluationFormAutomatedParticipantRole"
    ]
    """<p>The role of the automated participant that this evaluation form targets. This applies when the <code>ContactInteractionType</code> is <code>AUTOMATED</code>, and identifies which automated participant the evaluation is for, such as an Amazon Lex bot (<code>LEX_BOT</code>), an AI agent (<code>AI_AGENT</code>), or the system (<code>SYSTEM</code>).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationFormTargetConfiguration) -> dict:
    out: dict = {}
    import capo_connect.types.contact_interaction_type

    out["ContactInteractionType"] = (
        capo_connect.types.contact_interaction_type._serialize_json(
            value["contact_interaction_type"]
        )
    )
    if "automated_participant_role" in value:
        import capo_connect.types.evaluation_form_automated_participant_role

        out["AutomatedParticipantRole"] = (
            capo_connect.types.evaluation_form_automated_participant_role._serialize_json(
                value["automated_participant_role"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EvaluationFormTargetConfiguration:
    out: EvaluationFormTargetConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ContactInteractionType") is not None:
        import capo_connect.types.contact_interaction_type

        out["contact_interaction_type"] = (
            capo_connect.types.contact_interaction_type._deserialize_json(
                data["ContactInteractionType"]
            )
        )
    else:
        import typing

        out["contact_interaction_type"] = typing.cast(
            "capo_connect.types.contact_interaction_type.ContactInteractionType", ""
        )
    if data.get("AutomatedParticipantRole") is not None:
        import capo_connect.types.evaluation_form_automated_participant_role

        out["automated_participant_role"] = (
            capo_connect.types.evaluation_form_automated_participant_role._deserialize_json(
                data["AutomatedParticipantRole"]
            )
        )
    return out
