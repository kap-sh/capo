"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyAnnotationStatus``."""

from typing import Literal, TypeAlias, cast

AutomatedReasoningPolicyAnnotationStatus: TypeAlias = Literal[
    "APPLIED",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AutomatedReasoningPolicyAnnotationStatus:
    return cast(AutomatedReasoningPolicyAnnotationStatus, data)
