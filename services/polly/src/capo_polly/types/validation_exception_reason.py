"""Generated from Smithy shape ``com.amazonaws.polly#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

ValidationExceptionReason: TypeAlias = Literal[
    "unsupportedOperation",
    "fieldValidationFailed",
    "other",
    "invalidInboundEvent",
    "kmsKeyNotFound",
    "kmsKeyUnusable",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
