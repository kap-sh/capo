"""Generated from Smithy shape ``com.amazonaws.sagemaker#OptimizationJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.optimization_job_summary

OptimizationJobSummaries: TypeAlias = list[
    "capo_sagemaker.types.optimization_job_summary.OptimizationJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OptimizationJobSummaries:
    import capo_sagemaker.types.optimization_job_summary

    out: OptimizationJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.optimization_job_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
