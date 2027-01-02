"""Generated from Smithy shape ``com.amazonaws.connect#ContactInteractionType``."""

from typing import Literal, TypeAlias, cast

ContactInteractionType: TypeAlias = Literal[
    "AGENT",
    "AUTOMATED",
    "CUSTOMER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactInteractionType) -> str:
    return value


def _deserialize_json(data: str) -> ContactInteractionType:
    return cast(ContactInteractionType, data)
