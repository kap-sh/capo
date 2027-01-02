"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AggregatedUtterancesSortAttribute``."""

from typing import Literal, TypeAlias

AggregatedUtterancesSortAttribute: TypeAlias = Literal[
    "HitCount",
    "MissedCount",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AggregatedUtterancesSortAttribute) -> str:
    return value
