"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#InteractionStage``."""

from typing import Literal, TypeAlias, cast

InteractionStage: TypeAlias = Literal[
    "AUTOMATED_INTERACTION",
    "AGENT_INTERACTION",
    "AFTER_CONTACT_WORK",
]


# --- restJson1 ser/de ---
def serialize_json(value: InteractionStage) -> str:
    return value


def deserialize_json(data: str) -> InteractionStage:
    return cast(InteractionStage, data)
