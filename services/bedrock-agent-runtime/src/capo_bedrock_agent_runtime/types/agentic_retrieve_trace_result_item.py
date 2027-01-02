"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AgenticRetrieveTraceResultItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.agentic_retrieve_metadata
    import capo_bedrock_agent_runtime.types.agentic_retrieve_source_retriever
    import capo_bedrock_agent_runtime.types.retrieval_content


class AgenticRetrieveTraceResultItem(TypedDict, closed=True):
    content: NotRequired[
        "capo_bedrock_agent_runtime.types.retrieval_content.RetrievalContent"
    ]
    """<p>The retrieved content.</p>"""
    metadata: NotRequired[
        "capo_bedrock_agent_runtime.types.agentic_retrieve_metadata.AgenticRetrieveMetadata"
    ]
    """<p>Metadata associated with the retrieved item.</p>"""
    source_retriever: NotRequired[
        "capo_bedrock_agent_runtime.types.agentic_retrieve_source_retriever.AgenticRetrieveSourceRetriever"
    ]
    """<p>The source retriever that produced this result.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AgenticRetrieveTraceResultItem:
    out: AgenticRetrieveTraceResultItem = {}  # type: ignore[typeddict-item]
    if data.get("content") is not None:
        import capo_bedrock_agent_runtime.types.retrieval_content

        out["content"] = (
            capo_bedrock_agent_runtime.types.retrieval_content._deserialize_json(
                data["content"]
            )
        )
    if data.get("metadata") is not None:
        import capo_bedrock_agent_runtime.types.agentic_retrieve_metadata

        out["metadata"] = (
            capo_bedrock_agent_runtime.types.agentic_retrieve_metadata._deserialize_json(
                data["metadata"]
            )
        )
    if data.get("sourceRetriever") is not None:
        import capo_bedrock_agent_runtime.types.agentic_retrieve_source_retriever

        out["source_retriever"] = (
            capo_bedrock_agent_runtime.types.agentic_retrieve_source_retriever._deserialize_json(
                data["sourceRetriever"]
            )
        )
    return out
