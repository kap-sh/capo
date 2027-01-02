"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterOperationSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_operation_summary

ClusterOperationSummaries: TypeAlias = list[
    "capo_sagemaker.types.cluster_operation_summary.ClusterOperationSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ClusterOperationSummaries:
    import capo_sagemaker.types.cluster_operation_summary

    out: ClusterOperationSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.cluster_operation_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
