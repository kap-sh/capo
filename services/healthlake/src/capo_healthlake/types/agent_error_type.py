"""Generated from Smithy shape ``com.amazonaws.healthlake#AgentErrorType``."""

from typing import Literal, TypeAlias, cast

AgentErrorType: TypeAlias = Literal[
    "InternalServerException",
    "ResourceNotFoundException",
    "ValidationException",
    "AccessDeniedException",
    "ThrottlingException",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> AgentErrorType:
    return cast(AgentErrorType, data)
