"""Generated from Smithy shape ``com.amazonaws.kinesisvideomedia#StartSelectorType``."""

from typing import Literal, TypeAlias

StartSelectorType: TypeAlias = Literal[
    "FRAGMENT_NUMBER",
    "SERVER_TIMESTAMP",
    "PRODUCER_TIMESTAMP",
    "NOW",
    "EARLIEST",
    "CONTINUATION_TOKEN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: StartSelectorType) -> str:
    return value
