"""Generated from Smithy shape ``com.amazonaws.quicksight#PurchaseMode``."""

from typing import Literal, TypeAlias

PurchaseMode: TypeAlias = Literal[
    "MANUAL",
    "AUTO_PURCHASE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PurchaseMode) -> str:
    return value
