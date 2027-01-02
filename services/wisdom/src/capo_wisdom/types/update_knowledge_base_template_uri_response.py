"""Generated from Smithy shape ``com.amazonaws.wisdom#UpdateKnowledgeBaseTemplateUriResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wisdom.types.knowledge_base_data


class UpdateKnowledgeBaseTemplateUriResponse(TypedDict, closed=True):
    knowledge_base: NotRequired[
        "capo_wisdom.types.knowledge_base_data.KnowledgeBaseData"
    ]
    """<p>The knowledge base to update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateKnowledgeBaseTemplateUriResponse:
    out: UpdateKnowledgeBaseTemplateUriResponse = {}  # type: ignore[typeddict-item]
    if data.get("knowledgeBase") is not None:
        import capo_wisdom.types.knowledge_base_data

        out["knowledge_base"] = capo_wisdom.types.knowledge_base_data._deserialize_json(
            data["knowledgeBase"]
        )
    return out
