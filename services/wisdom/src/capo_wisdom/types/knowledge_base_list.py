"""Generated from Smithy shape ``com.amazonaws.wisdom#KnowledgeBaseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wisdom.types.knowledge_base_summary

KnowledgeBaseList: TypeAlias = list[
    "capo_wisdom.types.knowledge_base_summary.KnowledgeBaseSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KnowledgeBaseList:
    import capo_wisdom.types.knowledge_base_summary

    out: KnowledgeBaseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wisdom.types.knowledge_base_summary._deserialize_json(item))
    return out
