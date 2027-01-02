"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeploymentStageStatusSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.device_selection_config
    import capo_sagemaker.types.edge_deployment_config
    import capo_sagemaker.types.edge_deployment_status
    import capo_sagemaker.types.entity_name


class DeploymentStageStatusSummary(TypedDict, closed=True):
    stage_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the stage.</p>"""
    device_selection_config: NotRequired[
        "capo_sagemaker.types.device_selection_config.DeviceSelectionConfig"
    ]
    """<p>Configuration of the devices in the stage.</p>"""
    deployment_config: NotRequired[
        "capo_sagemaker.types.edge_deployment_config.EdgeDeploymentConfig"
    ]
    """<p>Configuration of the deployment details.</p>"""
    deployment_status: NotRequired[
        "capo_sagemaker.types.edge_deployment_status.EdgeDeploymentStatus"
    ]
    """<p>General status of the current state.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeploymentStageStatusSummary:
    out: DeploymentStageStatusSummary = {}  # type: ignore[typeddict-item]
    if data.get("StageName") is not None:
        out["stage_name"] = data["StageName"]
    if data.get("DeviceSelectionConfig") is not None:
        import capo_sagemaker.types.device_selection_config

        out["device_selection_config"] = (
            capo_sagemaker.types.device_selection_config._deserialize_aws_json_1_1(
                data["DeviceSelectionConfig"]
            )
        )
    if data.get("DeploymentConfig") is not None:
        import capo_sagemaker.types.edge_deployment_config

        out["deployment_config"] = (
            capo_sagemaker.types.edge_deployment_config._deserialize_aws_json_1_1(
                data["DeploymentConfig"]
            )
        )
    if data.get("DeploymentStatus") is not None:
        import capo_sagemaker.types.edge_deployment_status

        out["deployment_status"] = (
            capo_sagemaker.types.edge_deployment_status._deserialize_aws_json_1_1(
                data["DeploymentStatus"]
            )
        )
    return out
