"""Generated from Smithy shape ``com.amazonaws.bedrock#BatchDeleteEvaluationJobItems``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.batch_delete_evaluation_job_item

BatchDeleteEvaluationJobItems: TypeAlias = list[
    "capo_bedrock.types.batch_delete_evaluation_job_item.BatchDeleteEvaluationJobItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchDeleteEvaluationJobItems:
    import capo_bedrock.types.batch_delete_evaluation_job_item

    out: BatchDeleteEvaluationJobItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.batch_delete_evaluation_job_item._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: BatchDeleteEvaluationJobItems) -> list[Any]:
    import capo_bedrock.types.batch_delete_evaluation_job_item

    return [
        capo_bedrock.types.batch_delete_evaluation_job_item._redact_sensitive(item)
        for item in value
    ]
