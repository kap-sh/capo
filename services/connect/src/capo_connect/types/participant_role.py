"""Generated from Smithy shape ``com.amazonaws.connect#ParticipantRole``."""

from typing import Literal, TypeAlias, cast

ParticipantRole: TypeAlias = Literal[
    "AGENT",
    "CUSTOMER",
    "SYSTEM",
    "CUSTOM_BOT",
    "SUPERVISOR",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ParticipantRole) -> str:
    return value


def _deserialize_json(data: str) -> ParticipantRole:
    return cast(ParticipantRole, data)
