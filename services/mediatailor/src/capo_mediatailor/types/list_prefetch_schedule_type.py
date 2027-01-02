"""Generated from Smithy shape ``com.amazonaws.mediatailor#ListPrefetchScheduleType``."""

from typing import Literal, TypeAlias

ListPrefetchScheduleType: TypeAlias = Literal[
    "SINGLE",
    "RECURRING",
    "ALL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListPrefetchScheduleType) -> str:
    return value
