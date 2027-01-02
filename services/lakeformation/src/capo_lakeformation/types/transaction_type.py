"""Generated from Smithy shape ``com.amazonaws.lakeformation#TransactionType``."""

from typing import Literal, TypeAlias

TransactionType: TypeAlias = Literal[
    "READ_AND_WRITE",
    "READ_ONLY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TransactionType) -> str:
    return value
