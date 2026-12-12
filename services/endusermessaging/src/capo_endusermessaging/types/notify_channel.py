"""Generated from Smithy shape ``com.amazonaws.endusermessaging#NotifyChannel``."""

from typing import Literal, TypeAlias, cast

"""<p>The channel that delivers a verification code to the recipient.</p>"""
NotifyChannel: TypeAlias = Literal[
    "TEXT",
    "VOICE",
    "WHATSAPP",
]


# --- restJson1 ser/de ---
def serialize_json(value: NotifyChannel) -> str:
    return value


def deserialize_json(data: str) -> NotifyChannel:
    return cast(NotifyChannel, data)
