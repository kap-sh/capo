"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#CheckIngestedDocumentAclRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.data_source_id
    import capo_bedrock_agent_runtime.types.document_id
    import capo_bedrock_agent_runtime.types.knowledge_base_identifier
    import capo_bedrock_agent_runtime.types.user_context


class CheckIngestedDocumentAclRequest(TypedDict, closed=True):
    knowledge_base_id: "capo_bedrock_agent_runtime.types.knowledge_base_identifier.KnowledgeBaseIdentifier"
    """<p>The unique identifier of the knowledge base that contains the document.</p>"""
    data_source_id: "capo_bedrock_agent_runtime.types.data_source_id.DataSourceId"
    """<p>The unique identifier of the data source that contains the document.</p>"""
    document_id: "capo_bedrock_agent_runtime.types.document_id.DocumentId"
    """<p>The unique identifier of the document to check access for.</p>"""
    user_context: "capo_bedrock_agent_runtime.types.user_context.UserContext"
    """<p>The context object containing identity information for access control filtering, including user ID and optional group memberships used to evaluate the document access control list (ACL).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CheckIngestedDocumentAclRequest) -> dict:
    out: dict = {}
    out["documentId"] = value["document_id"]
    import capo_bedrock_agent_runtime.types.user_context

    out["userContext"] = capo_bedrock_agent_runtime.types.user_context._serialize_json(
        value["user_context"]
    )
    return out


def _redact_sensitive(value: CheckIngestedDocumentAclRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "user_context" in value:
        out["user_context"] = "*** Sensitive Data Redacted ***"
    return out
