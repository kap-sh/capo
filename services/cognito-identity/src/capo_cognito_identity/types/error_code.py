"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#ErrorCode``."""

from typing import Literal, TypeAlias, cast

ErrorCode: TypeAlias = Literal[
    "AccessDenied",
    "InternalServerError",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ErrorCode:
    return cast(ErrorCode, data)
