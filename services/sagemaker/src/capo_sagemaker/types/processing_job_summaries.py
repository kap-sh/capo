"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProcessingJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.processing_job_summary

ProcessingJobSummaries: TypeAlias = list[
    "capo_sagemaker.types.processing_job_summary.ProcessingJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProcessingJobSummaries:
    import capo_sagemaker.types.processing_job_summary

    out: ProcessingJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.processing_job_summary._deserialize_aws_json_1_1(item)
        )
    return out
