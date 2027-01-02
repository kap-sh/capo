"""Generated from Smithy shape ``com.amazonaws.sagemaker#AIWorkloadConfigSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_workload_config_summary

AIWorkloadConfigSummaryList: TypeAlias = list[
    "capo_sagemaker.types.ai_workload_config_summary.AIWorkloadConfigSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AIWorkloadConfigSummaryList:
    import capo_sagemaker.types.ai_workload_config_summary

    out: AIWorkloadConfigSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.ai_workload_config_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
