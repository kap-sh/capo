"""Generated from Smithy shape ``com.amazonaws.tnb#LcmOperationType``."""

from typing import Literal, TypeAlias, cast

LcmOperationType: TypeAlias = Literal[
    "INSTANTIATE",
    "UPDATE",
    "TERMINATE",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> LcmOperationType:
    return cast(LcmOperationType, data)
