"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AggregatedUtterancesFilterName``."""

from typing import Literal, TypeAlias

AggregatedUtterancesFilterName: TypeAlias = Literal["Utterance",]


# --- restJson1 ser/de ---
def _serialize_json(value: AggregatedUtterancesFilterName) -> str:
    return value
