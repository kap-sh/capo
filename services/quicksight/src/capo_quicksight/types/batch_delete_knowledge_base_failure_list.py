"""Generated from Smithy shape ``com.amazonaws.quicksight#BatchDeleteKnowledgeBaseFailureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.batch_delete_knowledge_base_failure

BatchDeleteKnowledgeBaseFailureList: TypeAlias = list[
    "capo_quicksight.types.batch_delete_knowledge_base_failure.BatchDeleteKnowledgeBaseFailure"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchDeleteKnowledgeBaseFailureList:
    import capo_quicksight.types.batch_delete_knowledge_base_failure

    out: BatchDeleteKnowledgeBaseFailureList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.batch_delete_knowledge_base_failure._deserialize_json(
                item
            )
        )
    return out
