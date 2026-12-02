"""Generated from Smithy shape ``com.amazonaws.appmonetization#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

"""Machine-readable reason a request failed validation."""
ValidationExceptionReason: TypeAlias = Literal[
    "UNKNOWN_OPERATION",
    "CANNOT_PARSE",
    "FIELD_VALIDATION_FAILED",
    "OTHER",
]


# --- restJson1 ser/de ---
def serialize_json(value: ValidationExceptionReason) -> str:
    return value


def deserialize_json(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
