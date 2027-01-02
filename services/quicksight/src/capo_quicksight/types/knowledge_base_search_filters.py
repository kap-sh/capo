"""Generated from Smithy shape ``com.amazonaws.quicksight#KnowledgeBaseSearchFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.knowledge_base_search_filter

KnowledgeBaseSearchFilters: TypeAlias = list[
    "capo_quicksight.types.knowledge_base_search_filter.KnowledgeBaseSearchFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: KnowledgeBaseSearchFilters) -> list:
    import capo_quicksight.types.knowledge_base_search_filter

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.knowledge_base_search_filter._serialize_json(item)
        )
    return out
