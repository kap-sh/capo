"""Generated from Smithy shape ``com.amazonaws.synthetics#RunType``."""

from typing import Literal, TypeAlias

RunType: TypeAlias = Literal[
    "CANARY_RUN",
    "DRY_RUN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RunType) -> str:
    return value
