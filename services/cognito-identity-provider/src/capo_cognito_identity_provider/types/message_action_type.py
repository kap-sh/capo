"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#MessageActionType``."""

from typing import Literal, TypeAlias

MessageActionType: TypeAlias = Literal[
    "RESEND",
    "SUPPRESS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MessageActionType) -> str:
    return value
