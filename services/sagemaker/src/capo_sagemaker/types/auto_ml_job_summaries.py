"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoMLJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_job_summary

AutoMLJobSummaries: TypeAlias = list[
    "capo_sagemaker.types.auto_ml_job_summary.AutoMLJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AutoMLJobSummaries:
    import capo_sagemaker.types.auto_ml_job_summary

    out: AutoMLJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.auto_ml_job_summary._deserialize_aws_json_1_1(item)
        )
    return out
