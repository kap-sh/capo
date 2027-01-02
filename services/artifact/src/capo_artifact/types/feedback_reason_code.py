"""Generated from Smithy shape ``com.amazonaws.artifact#FeedbackReasonCode``."""

from typing import Literal, TypeAlias

FeedbackReasonCode: TypeAlias = Literal[
    "OTHER",
    "PARTIAL_RESPONSE",
    "IRRELEVANT_RESPONSE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FeedbackReasonCode) -> str:
    return value
