"""Generated from Smithy shape ``com.amazonaws.sagemakermetrics#XAxisType``."""

from typing import Literal, TypeAlias

XAxisType: TypeAlias = Literal[
    "IterationNumber",
    "Timestamp",
]


# --- restJson1 ser/de ---
def _serialize_json(value: XAxisType) -> str:
    return value
