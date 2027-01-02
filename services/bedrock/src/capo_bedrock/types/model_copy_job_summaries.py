"""Generated from Smithy shape ``com.amazonaws.bedrock#ModelCopyJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.model_copy_job_summary

ModelCopyJobSummaries: TypeAlias = list[
    "capo_bedrock.types.model_copy_job_summary.ModelCopyJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ModelCopyJobSummaries:
    import capo_bedrock.types.model_copy_job_summary

    out: ModelCopyJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.model_copy_job_summary._deserialize_json(item))
    return out
