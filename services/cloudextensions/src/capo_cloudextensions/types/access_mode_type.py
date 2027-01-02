"""Generated from Smithy shape ``com.amazonaws.cloudextensions#AccessModeType``."""

from typing import Literal, TypeAlias, cast

"""The level of filesystem access."""
AccessModeType: TypeAlias = Literal[
    "READ_ONLY",
    "READ_WRITE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> AccessModeType:
    return cast(AccessModeType, data)
