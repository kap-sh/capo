"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#TargetedMessages``."""

from typing import Literal, TypeAlias, cast

TargetedMessages: TypeAlias = Literal[
    "ALL",
    "NONE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TargetedMessages) -> str:
    return value


def _deserialize_json(data: str) -> TargetedMessages:
    return cast(TargetedMessages, data)
