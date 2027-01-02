"""Generated from Smithy shape ``com.amazonaws.connectcontactlens#AutomatedInteractionSummaryFailureCode``."""

from typing import Literal, TypeAlias, cast

AutomatedInteractionSummaryFailureCode: TypeAlias = Literal[
    "QUOTA_EXCEEDED",
    "INSUFFICIENT_CONVERSATION_CONTENT",
    "FAILED_SAFETY_GUIDELINES",
    "INVALID_ANALYSIS_CONFIGURATION",
    "INTERNAL_ERROR",
    "CRIS_ONLY_FEATURE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AutomatedInteractionSummaryFailureCode:
    return cast(AutomatedInteractionSummaryFailureCode, data)
