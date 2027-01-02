"""Generated from Smithy shape ``com.amazonaws.sagemaker#EdgeDeploymentPlanSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.edge_deployment_plan_summary

EdgeDeploymentPlanSummaries: TypeAlias = list[
    "capo_sagemaker.types.edge_deployment_plan_summary.EdgeDeploymentPlanSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EdgeDeploymentPlanSummaries:
    import capo_sagemaker.types.edge_deployment_plan_summary

    out: EdgeDeploymentPlanSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.edge_deployment_plan_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
