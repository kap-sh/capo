"""Generated from Smithy shape ``com.amazonaws.qconnect#KnowledgeBaseAssociationData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.arn
    import capo_qconnect.types.uuid


class KnowledgeBaseAssociationData(TypedDict, closed=True):
    knowledge_base_id: NotRequired["capo_qconnect.types.uuid.Uuid"]
    """<p>The identifier of the knowledge base.</p>"""
    knowledge_base_arn: NotRequired["capo_qconnect.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the knowledge base.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KnowledgeBaseAssociationData:
    out: KnowledgeBaseAssociationData = {}  # type: ignore[typeddict-item]
    if data.get("knowledgeBaseId") is not None:
        out["knowledge_base_id"] = data["knowledgeBaseId"]
    if data.get("knowledgeBaseArn") is not None:
        out["knowledge_base_arn"] = data["knowledgeBaseArn"]
    return out
