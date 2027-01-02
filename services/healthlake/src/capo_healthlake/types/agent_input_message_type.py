"""Generated from Smithy shape ``com.amazonaws.healthlake#AgentInputMessageType``."""

from typing import Literal, TypeAlias

AgentInputMessageType: TypeAlias = Literal[
    "normal",
    "confirmation_response",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AgentInputMessageType) -> str:
    return value
