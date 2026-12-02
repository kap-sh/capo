"""Generated from Smithy shape ``com.amazonaws.connect#AutoEvaluationParticipantType``."""

from typing import Literal, TypeAlias, cast

AutoEvaluationParticipantType: TypeAlias = Literal[
    "AI_AGENT",
    "LEX_BOT",
]


# --- restJson1 ser/de ---
def serialize_json(value: AutoEvaluationParticipantType) -> str:
    return value


def deserialize_json(data: str) -> AutoEvaluationParticipantType:
    return cast(AutoEvaluationParticipantType, data)
