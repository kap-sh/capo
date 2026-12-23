"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AdminResetUserPasswordMessageActionType``."""

from typing import Literal, TypeAlias, cast

AdminResetUserPasswordMessageActionType: TypeAlias = Literal[
    "SEND",
    "SUPPRESS",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AdminResetUserPasswordMessageActionType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AdminResetUserPasswordMessageActionType:
    return cast(AdminResetUserPasswordMessageActionType, data)
