"""Generated from Smithy shape ``com.amazonaws.athena#QueryResultType``."""

from typing import Literal, TypeAlias

QueryResultType: TypeAlias = Literal[
    "DATA_MANIFEST",
    "DATA_ROWS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: QueryResultType) -> str:
    return value
