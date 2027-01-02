"""Generated from Smithy shape ``com.amazonaws.clouddirectory#RangeMode``."""

from typing import Literal, TypeAlias

RangeMode: TypeAlias = Literal[
    "FIRST",
    "LAST",
    "LAST_BEFORE_MISSING_VALUES",
    "INCLUSIVE",
    "EXCLUSIVE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RangeMode) -> str:
    return value
