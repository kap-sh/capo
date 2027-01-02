"""Generated from Smithy shape ``com.amazonaws.connect#AutoEvaluationParticipantSelectionMode``."""

from typing import Literal, TypeAlias, cast

AutoEvaluationParticipantSelectionMode: TypeAlias = Literal[
    "ALL",
    "SPECIFIC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutoEvaluationParticipantSelectionMode) -> str:
    return value


def _deserialize_json(data: str) -> AutoEvaluationParticipantSelectionMode:
    return cast(AutoEvaluationParticipantSelectionMode, data)
