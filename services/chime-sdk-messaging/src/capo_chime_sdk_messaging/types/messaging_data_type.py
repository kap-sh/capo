"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#MessagingDataType``."""

from typing import Literal, TypeAlias, cast

MessagingDataType: TypeAlias = Literal[
    "Channel",
    "ChannelMessage",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MessagingDataType) -> str:
    return value


def _deserialize_json(data: str) -> MessagingDataType:
    return cast(MessagingDataType, data)
