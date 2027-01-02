"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#DocumentOutputFormat``."""

from typing import Literal, TypeAlias

DocumentOutputFormat: TypeAlias = Literal[
    "RAW",
    "EXTRACTED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DocumentOutputFormat) -> str:
    return value
