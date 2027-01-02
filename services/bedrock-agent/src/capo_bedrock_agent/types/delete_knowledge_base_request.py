"""Generated from Smithy shape ``com.amazonaws.bedrockagent#DeleteKnowledgeBaseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.id


class DeleteKnowledgeBaseRequest(TypedDict, closed=True):
    knowledge_base_id: "capo_bedrock_agent.types.id.Id"
    """<p>The unique identifier of the knowledge base to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteKnowledgeBaseRequest) -> dict:
    out: dict = {}
    return out
