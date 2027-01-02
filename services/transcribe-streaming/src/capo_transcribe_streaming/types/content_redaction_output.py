"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#ContentRedactionOutput``."""

from typing import Literal, TypeAlias

ContentRedactionOutput: TypeAlias = Literal[
    "redacted",
    "redacted_and_unredacted",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContentRedactionOutput) -> str:
    return value
