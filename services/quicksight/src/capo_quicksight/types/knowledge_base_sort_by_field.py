"""Generated from Smithy shape ``com.amazonaws.quicksight#KnowledgeBaseSortByField``."""

from typing import Literal, TypeAlias

KnowledgeBaseSortByField: TypeAlias = Literal[
    "KNOWLEDGE_BASE_SIZE_BYTES",
    "CREATED_AT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: KnowledgeBaseSortByField) -> str:
    return value
