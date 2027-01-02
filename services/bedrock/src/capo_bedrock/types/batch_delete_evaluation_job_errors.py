"""Generated from Smithy shape ``com.amazonaws.bedrock#BatchDeleteEvaluationJobErrors``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.batch_delete_evaluation_job_error

BatchDeleteEvaluationJobErrors: TypeAlias = list[
    "capo_bedrock.types.batch_delete_evaluation_job_error.BatchDeleteEvaluationJobError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchDeleteEvaluationJobErrors:
    import capo_bedrock.types.batch_delete_evaluation_job_error

    out: BatchDeleteEvaluationJobErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.batch_delete_evaluation_job_error._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: BatchDeleteEvaluationJobErrors) -> list[Any]:
    import capo_bedrock.types.batch_delete_evaluation_job_error

    return [
        capo_bedrock.types.batch_delete_evaluation_job_error._redact_sensitive(item)
        for item in value
    ]
