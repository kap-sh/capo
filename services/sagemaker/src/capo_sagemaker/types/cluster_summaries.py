"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_summary

ClusterSummaries: TypeAlias = list[
    "capo_sagemaker.types.cluster_summary.ClusterSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ClusterSummaries:
    import capo_sagemaker.types.cluster_summary

    out: ClusterSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.cluster_summary._deserialize_aws_json_1_1(item))
    return out
