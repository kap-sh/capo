"""Generated from Smithy shape ``com.amazonaws.appconfigcloudextension#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

"""The reasons a request is invalid."""
ValidationExceptionReason: TypeAlias = Literal[
    "FIELD_VALIDATION_FAILED",
    "CANNOT_PARSE",
    "UNKNOWN_OPERATION",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ValidationExceptionReason) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
