"""Generated from Smithy shape ``com.amazonaws.wisdom#ContentReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wisdom.types.arn
    import capo_wisdom.types.uuid


class ContentReference(TypedDict, closed=True):
    knowledge_base_arn: NotRequired["capo_wisdom.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the knowledge base.</p>"""
    knowledge_base_id: NotRequired["capo_wisdom.types.uuid.Uuid"]
    """<p>The identifier of the knowledge base. This should not be a QUICK_RESPONSES type knowledge base if you're storing Wisdom Content resource to it.</p>"""
    content_arn: NotRequired["capo_wisdom.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the content.</p>"""
    content_id: NotRequired["capo_wisdom.types.uuid.Uuid"]
    """<p>The identifier of the content.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContentReference:
    out: ContentReference = {}  # type: ignore[typeddict-item]
    if data.get("knowledgeBaseArn") is not None:
        out["knowledge_base_arn"] = data["knowledgeBaseArn"]
    if data.get("knowledgeBaseId") is not None:
        out["knowledge_base_id"] = data["knowledgeBaseId"]
    if data.get("contentArn") is not None:
        out["content_arn"] = data["contentArn"]
    if data.get("contentId") is not None:
        out["content_id"] = data["contentId"]
    return out
