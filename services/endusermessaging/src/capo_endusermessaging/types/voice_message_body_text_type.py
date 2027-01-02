"""Generated from Smithy shape ``com.amazonaws.endusermessaging#VoiceMessageBodyTextType``."""

from typing import Literal, TypeAlias, cast

"""<p>The format of the text of a voice message: plain text or Speech Synthesis Markup Language (SSML).</p>"""
VoiceMessageBodyTextType: TypeAlias = Literal[
    "TEXT",
    "SSML",
]


# --- restJson1 ser/de ---
def _serialize_json(value: VoiceMessageBodyTextType) -> str:
    return value


def _deserialize_json(data: str) -> VoiceMessageBodyTextType:
    return cast(VoiceMessageBodyTextType, data)
