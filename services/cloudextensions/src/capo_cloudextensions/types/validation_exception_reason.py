"""Generated from Smithy shape ``com.amazonaws.cloudextensions#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

"""Why a request failed validation."""
ValidationExceptionReason: TypeAlias = Literal[
    "FIELD_VALIDATION_FAILED",
    "UNKNOWN_OPERATION",
    "CANNOT_PARSE",
]


# --- restJson1 ser/de ---
def serialize_json(value: ValidationExceptionReason) -> str:
    return value


def deserialize_json(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
