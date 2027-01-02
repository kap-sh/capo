"""Generated from Smithy shape ``com.amazonaws.bedrock#AutomatedReasoningPolicyBuildMessageType``."""

from typing import Literal, TypeAlias, cast

AutomatedReasoningPolicyBuildMessageType: TypeAlias = Literal[
    "INFO",
    "WARNING",
    "ERROR",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AutomatedReasoningPolicyBuildMessageType:
    return cast(AutomatedReasoningPolicyBuildMessageType, data)
