"""Generated from Smithy shape ``com.amazonaws.sagemaker#AlgorithmSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.algorithm_summary

AlgorithmSummaryList: TypeAlias = list[
    "capo_sagemaker.types.algorithm_summary.AlgorithmSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AlgorithmSummaryList:
    import capo_sagemaker.types.algorithm_summary

    out: AlgorithmSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.algorithm_summary._deserialize_aws_json_1_1(item)
        )
    return out
