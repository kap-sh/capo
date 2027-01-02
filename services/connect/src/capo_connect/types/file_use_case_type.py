"""Generated from Smithy shape ``com.amazonaws.connect#FileUseCaseType``."""

from typing import Literal, TypeAlias, cast

FileUseCaseType: TypeAlias = Literal[
    "CONTACT_ANALYSIS",
    "EMAIL_MESSAGE",
    "EMAIL_MESSAGE_PLAIN_TEXT",
    "EMAIL_MESSAGE_REDACTED",
    "EMAIL_MESSAGE_PLAIN_TEXT_REDACTED",
    "ATTACHMENT",
    "VOICE_RECORDING",
    "VOICEMAIL_RECORDING",
    "VOICEMAIL_RECORDING_REDACTED",
    "VOICEMAIL_ANALYSIS",
    "VOICEMAIL_ANALYSIS_REDACTED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FileUseCaseType) -> str:
    return value


def _deserialize_json(data: str) -> FileUseCaseType:
    return cast(FileUseCaseType, data)
