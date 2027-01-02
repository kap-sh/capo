"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ExtractionMode``."""

from typing import Literal, TypeAlias

ExtractionMode: TypeAlias = Literal["SKIP",]


# --- restJson1 ser/de ---
def _serialize_json(value: ExtractionMode) -> str:
    return value
