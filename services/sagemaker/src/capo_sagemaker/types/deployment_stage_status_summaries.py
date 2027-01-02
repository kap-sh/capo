"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeploymentStageStatusSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.deployment_stage_status_summary

DeploymentStageStatusSummaries: TypeAlias = list[
    "capo_sagemaker.types.deployment_stage_status_summary.DeploymentStageStatusSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DeploymentStageStatusSummaries:
    import capo_sagemaker.types.deployment_stage_status_summary

    out: DeploymentStageStatusSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.deployment_stage_status_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
