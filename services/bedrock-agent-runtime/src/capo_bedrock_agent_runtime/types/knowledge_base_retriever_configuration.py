"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#KnowledgeBaseRetrieverConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.knowledge_base_id
    import capo_bedrock_agent_runtime.types.retrieval_overrides


class KnowledgeBaseRetrieverConfiguration(TypedDict, closed=True):
    knowledge_base_id: (
        "capo_bedrock_agent_runtime.types.knowledge_base_id.KnowledgeBaseId"
    )
    """<p>The unique identifier of the knowledge base.</p>"""
    retrieval_overrides: NotRequired[
        "capo_bedrock_agent_runtime.types.retrieval_overrides.RetrievalOverrides"
    ]
    """<p>Overrides for retrieval behavior such as filters and result limits.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: KnowledgeBaseRetrieverConfiguration) -> dict:
    out: dict = {}
    out["knowledgeBaseId"] = value["knowledge_base_id"]
    if "retrieval_overrides" in value:
        import capo_bedrock_agent_runtime.types.retrieval_overrides

        out["retrievalOverrides"] = (
            capo_bedrock_agent_runtime.types.retrieval_overrides._serialize_json(
                value["retrieval_overrides"]
            )
        )
    return out


def _redact_sensitive(value: KnowledgeBaseRetrieverConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "retrieval_overrides" in value:
        import capo_bedrock_agent_runtime.types.retrieval_overrides

        out["retrieval_overrides"] = (
            capo_bedrock_agent_runtime.types.retrieval_overrides._redact_sensitive(
                value["retrieval_overrides"]
            )
        )
    return out
