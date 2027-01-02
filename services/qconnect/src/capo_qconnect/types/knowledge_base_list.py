"""Generated from Smithy shape ``com.amazonaws.qconnect#KnowledgeBaseList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.knowledge_base_summary

KnowledgeBaseList: TypeAlias = list[
    "capo_qconnect.types.knowledge_base_summary.KnowledgeBaseSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KnowledgeBaseList:
    import capo_qconnect.types.knowledge_base_summary

    out: KnowledgeBaseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.knowledge_base_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: KnowledgeBaseList) -> list[Any]:
    import capo_qconnect.types.knowledge_base_summary

    return [
        capo_qconnect.types.knowledge_base_summary._redact_sensitive(item)
        for item in value
    ]
