"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

ValidationExceptionReason: TypeAlias = Literal[
    "FIELD_VALIDATION_FAILED",
    "INVALID_CONFIGURATION",
    "INVALID_QUERY",
    "IAM_SYNCHRONIZATION_DELAY",
]


# --- restJson1 ser/de ---
def serialize_json(value: ValidationExceptionReason) -> str:
    return value


def deserialize_json(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
