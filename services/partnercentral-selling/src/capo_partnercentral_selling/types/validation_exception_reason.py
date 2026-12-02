"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

"""<p>The reason that a request failed validation. Valid values are <code>REQUEST_VALIDATION_FAILED</code> and <code>BUSINESS_VALIDATION_FAILED</code>.</p>"""
ValidationExceptionReason: TypeAlias = Literal[
    "REQUEST_VALIDATION_FAILED",
    "BUSINESS_VALIDATION_FAILED",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ValidationExceptionReason) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
