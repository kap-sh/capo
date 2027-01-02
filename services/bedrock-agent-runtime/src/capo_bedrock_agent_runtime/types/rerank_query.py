"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RerankQuery``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.rerank_query_content_type
    import capo_bedrock_agent_runtime.types.rerank_text_document


class RerankQuery(TypedDict, closed=True):
    type: "capo_bedrock_agent_runtime.types.rerank_query_content_type.RerankQueryContentType"
    """<p>The type of the query.</p>"""
    text_query: (
        "capo_bedrock_agent_runtime.types.rerank_text_document.RerankTextDocument"
    )
    """<p>Contains information about a text query.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RerankQuery) -> dict:
    out: dict = {}
    import capo_bedrock_agent_runtime.types.rerank_query_content_type

    out["type"] = (
        capo_bedrock_agent_runtime.types.rerank_query_content_type._serialize_json(
            value["type"]
        )
    )
    import capo_bedrock_agent_runtime.types.rerank_text_document

    out["textQuery"] = (
        capo_bedrock_agent_runtime.types.rerank_text_document._serialize_json(
            value["text_query"]
        )
    )
    return out
