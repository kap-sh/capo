"""Generated from Smithy shape ``com.amazonaws.connect#EmailHeaderType``."""

from typing import Literal, TypeAlias

EmailHeaderType: TypeAlias = Literal[
    "REFERENCES",
    "MESSAGE_ID",
    "IN_REPLY_TO",
    "X_SES_SPAM_VERDICT",
    "X_SES_VIRUS_VERDICT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EmailHeaderType) -> str:
    return value
