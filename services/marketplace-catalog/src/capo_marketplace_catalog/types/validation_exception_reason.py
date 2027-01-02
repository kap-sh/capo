"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

ValidationExceptionReason: TypeAlias = Literal[
    "UnknownOperation",
    "CannotParse",
    "FieldValidationFailed",
    "Other",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
