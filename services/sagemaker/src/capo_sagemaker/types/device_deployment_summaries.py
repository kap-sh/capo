"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeviceDeploymentSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.device_deployment_summary

DeviceDeploymentSummaries: TypeAlias = list[
    "capo_sagemaker.types.device_deployment_summary.DeviceDeploymentSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DeviceDeploymentSummaries:
    import capo_sagemaker.types.device_deployment_summary

    out: DeviceDeploymentSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.device_deployment_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
