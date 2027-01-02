"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FileSourceType``."""

from typing import Literal, TypeAlias

FileSourceType: TypeAlias = Literal[
    "S3",
    "BYTE_CONTENT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: FileSourceType) -> str:
    return value
