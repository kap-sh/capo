"""Generated from Smithy shape ``com.amazonaws.artifact#QueryStatus``."""

from typing import Literal, TypeAlias, cast

QueryStatus: TypeAlias = Literal[
    "PROCESSING",
    "COMPLETED",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> QueryStatus:
    return cast(QueryStatus, data)
