"""Generated from Smithy shape ``com.amazonaws.sagemaker#EdgeDeploymentModelConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.edge_deployment_model_config

EdgeDeploymentModelConfigs: TypeAlias = list[
    "capo_sagemaker.types.edge_deployment_model_config.EdgeDeploymentModelConfig"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EdgeDeploymentModelConfigs) -> list:
    import capo_sagemaker.types.edge_deployment_model_config

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.edge_deployment_model_config._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> EdgeDeploymentModelConfigs:
    import capo_sagemaker.types.edge_deployment_model_config

    out: EdgeDeploymentModelConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.edge_deployment_model_config._deserialize_aws_json_1_1(
                item
            )
        )
    return out
