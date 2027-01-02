"""Generated from Smithy shape ``com.amazonaws.sagemaker#EdgePackagingJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.edge_packaging_job_summary

EdgePackagingJobSummaries: TypeAlias = list[
    "capo_sagemaker.types.edge_packaging_job_summary.EdgePackagingJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EdgePackagingJobSummaries:
    import capo_sagemaker.types.edge_packaging_job_summary

    out: EdgePackagingJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.edge_packaging_job_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
