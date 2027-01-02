"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RerankSource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.rerank_document
    import capo_bedrock_agent_runtime.types.rerank_source_type


class RerankSource(TypedDict, closed=True):
    type: "capo_bedrock_agent_runtime.types.rerank_source_type.RerankSourceType"
    """<p>The type of the source.</p>"""
    inline_document_source: (
        "capo_bedrock_agent_runtime.types.rerank_document.RerankDocument"
    )
    """<p>Contains an inline definition of a source for reranking.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RerankSource) -> dict:
    out: dict = {}
    import capo_bedrock_agent_runtime.types.rerank_source_type

    out["type"] = capo_bedrock_agent_runtime.types.rerank_source_type._serialize_json(
        value["type"]
    )
    import capo_bedrock_agent_runtime.types.rerank_document

    out["inlineDocumentSource"] = (
        capo_bedrock_agent_runtime.types.rerank_document._serialize_json(
            value["inline_document_source"]
        )
    )
    return out
