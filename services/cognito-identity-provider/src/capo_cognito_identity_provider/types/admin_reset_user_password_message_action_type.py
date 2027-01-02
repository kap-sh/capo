"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AdminResetUserPasswordMessageActionType``."""

from typing import Literal, TypeAlias

AdminResetUserPasswordMessageActionType: TypeAlias = Literal[
    "SEND",
    "SUPPRESS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AdminResetUserPasswordMessageActionType) -> str:
    return value
