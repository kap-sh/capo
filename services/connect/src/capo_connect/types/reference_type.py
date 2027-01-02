"""Generated from Smithy shape ``com.amazonaws.connect#ReferenceType``."""

from typing import Literal, TypeAlias, cast

ReferenceType: TypeAlias = Literal[
    "URL",
    "ATTACHMENT",
    "CONTACT_ANALYSIS",
    "NUMBER",
    "STRING",
    "DATE",
    "EMAIL",
    "EMAIL_MESSAGE",
    "EMAIL_MESSAGE_PLAIN_TEXT",
    "EMAIL_MESSAGE_PLAIN_TEXT_REDACTED",
    "EMAIL_MESSAGE_REDACTED",
    "VOICEMAIL_RECORDING",
    "VOICEMAIL_RECORDING_REDACTED",
    "VOICEMAIL_ANALYSIS",
    "VOICEMAIL_ANALYSIS_REDACTED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReferenceType) -> str:
    return value


def _deserialize_json(data: str) -> ReferenceType:
    return cast(ReferenceType, data)
