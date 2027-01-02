"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterSchedulerConfigSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_scheduler_config_summary

ClusterSchedulerConfigSummaryList: TypeAlias = list[
    "capo_sagemaker.types.cluster_scheduler_config_summary.ClusterSchedulerConfigSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ClusterSchedulerConfigSummaryList:
    import capo_sagemaker.types.cluster_scheduler_config_summary

    out: ClusterSchedulerConfigSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.cluster_scheduler_config_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
