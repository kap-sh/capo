"""Generated from Smithy shape ``com.amazonaws.connect#ContactParticipantRole``."""

from typing import Literal, TypeAlias, cast

ContactParticipantRole: TypeAlias = Literal[
    "AGENT",
    "SYSTEM",
    "CUSTOM_BOT",
    "CUSTOMER",
    "LEX_BOT",
    "AI_AGENT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactParticipantRole) -> str:
    return value


def _deserialize_json(data: str) -> ContactParticipantRole:
    return cast(ContactParticipantRole, data)
