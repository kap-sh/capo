"""Generated from Smithy shape ``com.amazonaws.lakeformation#TransactionStatusFilter``."""

from typing import Literal, TypeAlias

TransactionStatusFilter: TypeAlias = Literal[
    "ALL",
    "COMPLETED",
    "ACTIVE",
    "COMMITTED",
    "ABORTED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TransactionStatusFilter) -> str:
    return value
