"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsUtteranceAttributeName``."""

from typing import Literal, TypeAlias

AnalyticsUtteranceAttributeName: TypeAlias = Literal["LastUsedIntent",]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsUtteranceAttributeName) -> str:
    return value
