"""Generated from Smithy shape ``com.amazonaws.bedrock#EvaluationRagConfigSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.evaluation_bedrock_knowledge_base_identifiers
    import capo_bedrock.types.evaluation_precomputed_rag_source_identifiers


class EvaluationRagConfigSummary(TypedDict, closed=True):
    bedrock_knowledge_base_identifiers: NotRequired[
        "capo_bedrock.types.evaluation_bedrock_knowledge_base_identifiers.EvaluationBedrockKnowledgeBaseIdentifiers"
    ]
    """<p>The Amazon Resource Names (ARNs) of the Knowledge Base resources used for a Knowledge Base evaluation job where Amazon Bedrock invokes the Knowledge Base for you.</p>"""
    precomputed_rag_source_identifiers: NotRequired[
        "capo_bedrock.types.evaluation_precomputed_rag_source_identifiers.EvaluationPrecomputedRagSourceIdentifiers"
    ]
    """<p>A label that identifies the RAG sources used for a Knowledge Base evaluation job where you provide your own inference response data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EvaluationRagConfigSummary:
    out: EvaluationRagConfigSummary = {}  # type: ignore[typeddict-item]
    if data.get("bedrockKnowledgeBaseIdentifiers") is not None:
        import capo_bedrock.types.evaluation_bedrock_knowledge_base_identifiers

        out["bedrock_knowledge_base_identifiers"] = (
            capo_bedrock.types.evaluation_bedrock_knowledge_base_identifiers._deserialize_json(
                data["bedrockKnowledgeBaseIdentifiers"]
            )
        )
    if data.get("precomputedRagSourceIdentifiers") is not None:
        import capo_bedrock.types.evaluation_precomputed_rag_source_identifiers

        out["precomputed_rag_source_identifiers"] = (
            capo_bedrock.types.evaluation_precomputed_rag_source_identifiers._deserialize_json(
                data["precomputedRagSourceIdentifiers"]
            )
        )
    return out
