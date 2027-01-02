"""Generated from Smithy shape ``com.amazonaws.bedrock#EvaluationBedrockKnowledgeBaseIdentifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.knowledge_base_id

EvaluationBedrockKnowledgeBaseIdentifiers: TypeAlias = list[
    "capo_bedrock.types.knowledge_base_id.KnowledgeBaseId"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvaluationBedrockKnowledgeBaseIdentifiers:
    return [item for item in data if item is not None]
