"""Generated from Smithy shape ``com.amazonaws.connect#ContactMediaProcessingFailureMode``."""

from typing import Literal, TypeAlias

ContactMediaProcessingFailureMode: TypeAlias = Literal[
    "DELIVER_UNPROCESSED_MESSAGE",
    "DO_NOT_DELIVER_UNPROCESSED_MESSAGE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContactMediaProcessingFailureMode) -> str:
    return value
