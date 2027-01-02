"""Generated from Smithy shape ``com.amazonaws.notificationscontacts#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

ValidationExceptionReason: TypeAlias = Literal[
    "fieldValidationFailed",
    "other",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
