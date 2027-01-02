"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeploymentStages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.deployment_stage

DeploymentStages: TypeAlias = list[
    "capo_sagemaker.types.deployment_stage.DeploymentStage"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeploymentStages) -> list:
    import capo_sagemaker.types.deployment_stage

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.deployment_stage._serialize_aws_json_1_1(item))
    return out
