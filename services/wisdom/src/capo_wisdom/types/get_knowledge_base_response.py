"""Generated from Smithy shape ``com.amazonaws.wisdom#GetKnowledgeBaseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wisdom.types.knowledge_base_data


class GetKnowledgeBaseResponse(TypedDict, closed=True):
    knowledge_base: NotRequired[
        "capo_wisdom.types.knowledge_base_data.KnowledgeBaseData"
    ]
    """<p>The knowledge base.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetKnowledgeBaseResponse:
    out: GetKnowledgeBaseResponse = {}  # type: ignore[typeddict-item]
    if data.get("knowledgeBase") is not None:
        import capo_wisdom.types.knowledge_base_data

        out["knowledge_base"] = capo_wisdom.types.knowledge_base_data._deserialize_json(
            data["knowledgeBase"]
        )
    return out
