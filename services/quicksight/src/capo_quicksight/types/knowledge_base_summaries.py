"""Generated from Smithy shape ``com.amazonaws.quicksight#KnowledgeBaseSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.knowledge_base_summary

KnowledgeBaseSummaries: TypeAlias = list[
    "capo_quicksight.types.knowledge_base_summary.KnowledgeBaseSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KnowledgeBaseSummaries:
    import capo_quicksight.types.knowledge_base_summary

    out: KnowledgeBaseSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.knowledge_base_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: KnowledgeBaseSummaries) -> list[Any]:
    import capo_quicksight.types.knowledge_base_summary

    return [
        capo_quicksight.types.knowledge_base_summary._redact_sensitive(item)
        for item in value
    ]
