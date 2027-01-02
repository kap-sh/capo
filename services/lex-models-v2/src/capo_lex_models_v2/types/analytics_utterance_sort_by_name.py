"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsUtteranceSortByName``."""

from typing import Literal, TypeAlias

AnalyticsUtteranceSortByName: TypeAlias = Literal["UtteranceTimestamp",]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsUtteranceSortByName) -> str:
    return value
