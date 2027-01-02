"""Generated from Smithy shape ``com.amazonaws.sagemaker#ComputeQuotaSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.compute_quota_summary

ComputeQuotaSummaryList: TypeAlias = list[
    "capo_sagemaker.types.compute_quota_summary.ComputeQuotaSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ComputeQuotaSummaryList:
    import capo_sagemaker.types.compute_quota_summary

    out: ComputeQuotaSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.compute_quota_summary._deserialize_aws_json_1_1(item)
        )
    return out
