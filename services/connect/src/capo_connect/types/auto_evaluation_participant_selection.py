"""Generated from Smithy shape ``com.amazonaws.connect#AutoEvaluationParticipantSelection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.auto_evaluation_participant_identifier_list
    import capo_connect.types.auto_evaluation_participant_selection_mode
    import capo_connect.types.auto_evaluation_participant_type


class AutoEvaluationParticipantSelection(TypedDict, closed=True):
    participant_type: "capo_connect.types.auto_evaluation_participant_type.AutoEvaluationParticipantType"
    """<p>The type of automated participant to evaluate. If the evaluation form specifies an automated participant role, this value must match it.</p>"""
    selection_mode: "capo_connect.types.auto_evaluation_participant_selection_mode.AutoEvaluationParticipantSelectionMode"
    """<p>Whether to evaluate all participants of the specified type in the contact (<code>ALL</code>) or only the participants listed in <code>ParticipantIdentifiers</code> (<code>SPECIFIC</code>).</p>"""
    participant_identifiers: NotRequired[
        "capo_connect.types.auto_evaluation_participant_identifier_list.AutoEvaluationParticipantIdentifierList"
    ]
    """<p>The identifiers of the participants to evaluate. Each entry can be a resource ID or an ARN of an AI agent or an Amazon Lex bot alias; version qualifiers are ignored. This field is required when <code>SelectionMode</code> is <code>SPECIFIC</code>, and is not supported when <code>SelectionMode</code> is <code>ALL</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AutoEvaluationParticipantSelection) -> dict:
    out: dict = {}
    import capo_connect.types.auto_evaluation_participant_type

    out["ParticipantType"] = (
        capo_connect.types.auto_evaluation_participant_type._serialize_json(
            value["participant_type"]
        )
    )
    import capo_connect.types.auto_evaluation_participant_selection_mode

    out["SelectionMode"] = (
        capo_connect.types.auto_evaluation_participant_selection_mode._serialize_json(
            value["selection_mode"]
        )
    )
    if "participant_identifiers" in value:
        import capo_connect.types.auto_evaluation_participant_identifier_list

        out["ParticipantIdentifiers"] = (
            capo_connect.types.auto_evaluation_participant_identifier_list._serialize_json(
                value["participant_identifiers"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AutoEvaluationParticipantSelection:
    out: AutoEvaluationParticipantSelection = {}  # type: ignore[typeddict-item]
    if data.get("ParticipantType") is not None:
        import capo_connect.types.auto_evaluation_participant_type

        out["participant_type"] = (
            capo_connect.types.auto_evaluation_participant_type._deserialize_json(
                data["ParticipantType"]
            )
        )
    else:
        import typing

        out["participant_type"] = typing.cast(
            "capo_connect.types.auto_evaluation_participant_type.AutoEvaluationParticipantType",
            "",
        )
    if data.get("SelectionMode") is not None:
        import capo_connect.types.auto_evaluation_participant_selection_mode

        out["selection_mode"] = (
            capo_connect.types.auto_evaluation_participant_selection_mode._deserialize_json(
                data["SelectionMode"]
            )
        )
    else:
        import typing

        out["selection_mode"] = typing.cast(
            "capo_connect.types.auto_evaluation_participant_selection_mode.AutoEvaluationParticipantSelectionMode",
            "",
        )
    if data.get("ParticipantIdentifiers") is not None:
        import capo_connect.types.auto_evaluation_participant_identifier_list

        out["participant_identifiers"] = (
            capo_connect.types.auto_evaluation_participant_identifier_list._deserialize_json(
                data["ParticipantIdentifiers"]
            )
        )
    return out
