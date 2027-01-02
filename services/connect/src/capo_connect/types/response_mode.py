"""Generated from Smithy shape ``com.amazonaws.connect#ResponseMode``."""

from typing import Literal, TypeAlias

ResponseMode: TypeAlias = Literal[
    "INCREMENTAL",
    "COMPLETE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResponseMode) -> str:
    return value
