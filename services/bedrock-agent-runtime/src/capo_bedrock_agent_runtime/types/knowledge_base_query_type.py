"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#KnowledgeBaseQueryType``."""

from typing import Literal, TypeAlias

KnowledgeBaseQueryType: TypeAlias = Literal[
    "TEXT",
    "IMAGE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: KnowledgeBaseQueryType) -> str:
    return value
