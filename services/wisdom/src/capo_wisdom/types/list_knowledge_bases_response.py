"""Generated from Smithy shape ``com.amazonaws.wisdom#ListKnowledgeBasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wisdom.types.knowledge_base_list
    import capo_wisdom.types.non_empty_string


class ListKnowledgeBasesResponse(TypedDict, closed=True):
    knowledge_base_summaries: "capo_wisdom.types.knowledge_base_list.KnowledgeBaseList"
    """<p>Information about the knowledge bases.</p>"""
    next_token: NotRequired["capo_wisdom.types.non_empty_string.NonEmptyString"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListKnowledgeBasesResponse:
    out: ListKnowledgeBasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("knowledgeBaseSummaries") is not None:
        import capo_wisdom.types.knowledge_base_list

        out["knowledge_base_summaries"] = (
            capo_wisdom.types.knowledge_base_list._deserialize_json(
                data["knowledgeBaseSummaries"]
            )
        )
    else:
        out["knowledge_base_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
