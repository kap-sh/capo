"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormAutomatedParticipantRole``."""

from typing import Literal, TypeAlias, cast

EvaluationFormAutomatedParticipantRole: TypeAlias = Literal[
    "LEX_BOT",
    "AI_AGENT",
    "SYSTEM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationFormAutomatedParticipantRole) -> str:
    return value


def _deserialize_json(data: str) -> EvaluationFormAutomatedParticipantRole:
    return cast(EvaluationFormAutomatedParticipantRole, data)
