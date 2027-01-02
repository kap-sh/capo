"""Generated from Smithy shape ``com.amazonaws.sagemaker#TransformJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.transform_job_summary

TransformJobSummaries: TypeAlias = list[
    "capo_sagemaker.types.transform_job_summary.TransformJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TransformJobSummaries:
    import capo_sagemaker.types.transform_job_summary

    out: TransformJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.transform_job_summary._deserialize_aws_json_1_1(item)
        )
    return out
