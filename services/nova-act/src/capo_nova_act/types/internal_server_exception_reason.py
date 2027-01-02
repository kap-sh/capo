"""Generated from Smithy shape ``com.amazonaws.novaact#InternalServerExceptionReason``."""

from typing import Literal, TypeAlias, cast

InternalServerExceptionReason: TypeAlias = Literal[
    "InvalidModelGeneration",
    "RequestTokenLimitExceeded",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> InternalServerExceptionReason:
    return cast(InternalServerExceptionReason, data)
