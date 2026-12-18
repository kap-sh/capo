"""Generated from Smithy shape ``com.amazonaws.wisdom#DeleteQuickResponseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wisdom.types.uuid_or_arn


class DeleteQuickResponseRequest(TypedDict, closed=True):
    knowledge_base_id: "capo_wisdom.types.uuid_or_arn.UuidOrArn"
    """<p>The knowledge base from which the quick response is deleted. The identifier of the knowledge base. This should not be a QUICK_RESPONSES type knowledge base if you're storing Wisdom Content resource to it.</p>"""
    quick_response_id: "capo_wisdom.types.uuid_or_arn.UuidOrArn"
    """<p>The identifier of the quick response to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteQuickResponseRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteQuickResponseRequest:
    out: DeleteQuickResponseRequest = {}  # type: ignore[typeddict-item]
    if data.get("knowledgeBaseId") is not None:
        out["knowledge_base_id"] = data["knowledgeBaseId"]
    else:
        out["knowledge_base_id"] = ""
    if data.get("quickResponseId") is not None:
        out["quick_response_id"] = data["quickResponseId"]
    else:
        out["quick_response_id"] = ""
    return out
