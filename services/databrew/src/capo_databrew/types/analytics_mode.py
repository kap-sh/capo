"""Generated from Smithy shape ``com.amazonaws.databrew#AnalyticsMode``."""

from typing import Literal, TypeAlias

AnalyticsMode: TypeAlias = Literal[
    "ENABLE",
    "DISABLE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsMode) -> str:
    return value
