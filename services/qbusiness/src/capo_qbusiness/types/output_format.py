"""Generated from Smithy shape ``com.amazonaws.qbusiness#OutputFormat``."""

from typing import Literal, TypeAlias

OutputFormat: TypeAlias = Literal[
    "RAW",
    "EXTRACTED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: OutputFormat) -> str:
    return value
