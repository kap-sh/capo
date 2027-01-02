"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#GenerationSortByAttribute``."""

from typing import Literal, TypeAlias

GenerationSortByAttribute: TypeAlias = Literal[
    "creationStartTime",
    "lastUpdatedTime",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GenerationSortByAttribute) -> str:
    return value
