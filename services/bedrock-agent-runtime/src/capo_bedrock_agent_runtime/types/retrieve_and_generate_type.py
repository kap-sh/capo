"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RetrieveAndGenerateType``."""

from typing import Literal, TypeAlias

RetrieveAndGenerateType: TypeAlias = Literal[
    "KNOWLEDGE_BASE",
    "EXTERNAL_SOURCES",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RetrieveAndGenerateType) -> str:
    return value
