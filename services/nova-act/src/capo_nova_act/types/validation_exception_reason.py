"""Generated from Smithy shape ``com.amazonaws.novaact#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

ValidationExceptionReason: TypeAlias = Literal[
    "FieldValidationFailed",
    "InvalidStatus",
    "GuardrailIntervened",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
