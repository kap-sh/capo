"""Generated from Smithy shape ``com.amazonaws.payments#AccessDeniedExceptionReason``."""

from typing import Literal, TypeAlias, cast

AccessDeniedExceptionReason: TypeAlias = Literal[
    "NOT_AUTHORIZED",
    "INVALID_ACCOUNT_STATE",
    "OTHER",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: AccessDeniedExceptionReason) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> AccessDeniedExceptionReason:
    return cast(AccessDeniedExceptionReason, data)
