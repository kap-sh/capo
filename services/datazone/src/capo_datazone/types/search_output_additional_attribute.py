"""Generated from Smithy shape ``com.amazonaws.datazone#SearchOutputAdditionalAttribute``."""

from typing import Literal, TypeAlias

SearchOutputAdditionalAttribute: TypeAlias = Literal[
    "FORMS",
    "TIME_SERIES_DATA_POINT_FORMS",
    "TEXT_MATCH_RATIONALE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SearchOutputAdditionalAttribute) -> str:
    return value
