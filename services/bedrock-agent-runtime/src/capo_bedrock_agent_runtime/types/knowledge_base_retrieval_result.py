"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#KnowledgeBaseRetrievalResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_bedrock_agent_runtime.errors import DeserializationError

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.document_id
    import capo_bedrock_agent_runtime.types.retrieval_result_content
    import capo_bedrock_agent_runtime.types.retrieval_result_location
    import capo_bedrock_agent_runtime.types.retrieval_result_metadata


class KnowledgeBaseRetrievalResult(TypedDict, closed=True):
    content: "capo_bedrock_agent_runtime.types.retrieval_result_content.RetrievalResultContent"
    """<p>Contains information about the content of the chunk.</p>"""
    location: NotRequired[
        "capo_bedrock_agent_runtime.types.retrieval_result_location.RetrievalResultLocation"
    ]
    """<p>Contains information about the location of the data source.</p>"""
    score: NotRequired["float"]
    """<p>The level of relevance of the result to the query.</p>"""
    metadata: NotRequired[
        "capo_bedrock_agent_runtime.types.retrieval_result_metadata.RetrievalResultMetadata"
    ]
    """<p>Contains metadata attributes and their values for the file in the data source. For more information, see <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base-ds.html#kb-ds-metadata">Metadata and filtering</a>.</p>"""
    document_id: NotRequired["capo_bedrock_agent_runtime.types.document_id.DocumentId"]
    """<p>The unique identifier of the document. Use with <code>GetDocumentContent</code> to retrieve the full document.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KnowledgeBaseRetrievalResult:
    out: KnowledgeBaseRetrievalResult = {}  # type: ignore[typeddict-item]
    if data.get("content") is not None:
        import capo_bedrock_agent_runtime.types.retrieval_result_content

        out["content"] = (
            capo_bedrock_agent_runtime.types.retrieval_result_content._deserialize_json(
                data["content"]
            )
        )
    else:
        raise DeserializationError("KnowledgeBaseRetrievalResult.content required")
    if data.get("location") is not None:
        import capo_bedrock_agent_runtime.types.retrieval_result_location

        out["location"] = (
            capo_bedrock_agent_runtime.types.retrieval_result_location._deserialize_json(
                data["location"]
            )
        )
    if data.get("score") is not None:
        out["score"] = float(data["score"])
    if data.get("metadata") is not None:
        import capo_bedrock_agent_runtime.types.retrieval_result_metadata

        out["metadata"] = (
            capo_bedrock_agent_runtime.types.retrieval_result_metadata._deserialize_json(
                data["metadata"]
            )
        )
    if data.get("documentId") is not None:
        out["document_id"] = data["documentId"]
    return out


def _redact_sensitive(value: KnowledgeBaseRetrievalResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    if "location" in value:
        out["location"] = "*** Sensitive Data Redacted ***"
    if "metadata" in value:
        out["metadata"] = "*** Sensitive Data Redacted ***"
    return out
