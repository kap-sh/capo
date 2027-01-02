"""Generated from Smithy shape ``com.amazonaws.neptunegraph#QueryStateInput``."""

from typing import Literal, TypeAlias

QueryStateInput: TypeAlias = Literal[
    "ALL",
    "RUNNING",
    "WAITING",
    "CANCELLING",
]


# --- restJson1 ser/de ---
def _serialize_json(value: QueryStateInput) -> str:
    return value
