"""Generated from Smithy shape ``com.amazonaws.appmonetization#UsageSpread``."""

from typing import Literal, TypeAlias

"""How similar customers of one type are in how much they use the app."""
UsageSpread: TypeAlias = Literal[
    "SIMILAR",
    "NORMAL",
    "VARIED",
    "EXTREME",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UsageSpread) -> str:
    return value
