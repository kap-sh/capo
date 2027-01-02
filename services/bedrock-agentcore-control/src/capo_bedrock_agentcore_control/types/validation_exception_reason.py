"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

ValidationExceptionReason: TypeAlias = Literal[
    "CannotParse",
    "FieldValidationFailed",
    "IdempotentParameterMismatchException",
    "EventInOtherSession",
    "ResourceConflict",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
