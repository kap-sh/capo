"""Generated from Smithy shape ``com.amazonaws.connect#AutoEvaluationParticipantIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.auto_evaluation_participant_identifier

AutoEvaluationParticipantIdentifierList: TypeAlias = list[
    "capo_connect.types.auto_evaluation_participant_identifier.AutoEvaluationParticipantIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutoEvaluationParticipantIdentifierList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AutoEvaluationParticipantIdentifierList:
    return [item for item in data if item is not None]
