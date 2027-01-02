"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

"""<p>The reason why the request failed validation.</p>"""
ValidationExceptionReason: TypeAlias = Literal[
    "UNKNOWN_OPERATION",
    "CANNOT_PARSE",
    "FIELD_VALIDATION_FAILED",
    "OTHER",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
