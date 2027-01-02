"""Generated from Smithy shape ``com.amazonaws.billingconductor#SearchOption``."""

from typing import Literal, TypeAlias

SearchOption: TypeAlias = Literal["STARTS_WITH",]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchOption) -> str:
    return value
