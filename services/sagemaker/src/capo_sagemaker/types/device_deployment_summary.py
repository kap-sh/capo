"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeviceDeploymentSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.device_arn
    import capo_sagemaker.types.device_deployment_status
    import capo_sagemaker.types.device_description
    import capo_sagemaker.types.device_name
    import capo_sagemaker.types.edge_deployment_plan_arn
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.string
    import capo_sagemaker.types.timestamp


class DeviceDeploymentSummary(TypedDict, closed=True):
    edge_deployment_plan_arn: NotRequired[
        "capo_sagemaker.types.edge_deployment_plan_arn.EdgeDeploymentPlanArn"
    ]
    """<p>The ARN of the edge deployment plan.</p>"""
    edge_deployment_plan_name: NotRequired[
        "capo_sagemaker.types.entity_name.EntityName"
    ]
    """<p>The name of the edge deployment plan.</p>"""
    stage_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the stage in the edge deployment plan.</p>"""
    deployed_stage_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the deployed stage.</p>"""
    device_fleet_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the fleet to which the device belongs to.</p>"""
    device_name: NotRequired["capo_sagemaker.types.device_name.DeviceName"]
    """<p>The name of the device.</p>"""
    device_arn: NotRequired["capo_sagemaker.types.device_arn.DeviceArn"]
    """<p>The ARN of the device.</p>"""
    device_deployment_status: NotRequired[
        "capo_sagemaker.types.device_deployment_status.DeviceDeploymentStatus"
    ]
    """<p>The deployment status of the device.</p>"""
    device_deployment_status_message: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The detailed error message for the deployoment status result.</p>"""
    description: NotRequired[
        "capo_sagemaker.types.device_description.DeviceDescription"
    ]
    """<p>The description of the device.</p>"""
    deployment_start_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the deployment on the device started.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeviceDeploymentSummary:
    out: DeviceDeploymentSummary = {}  # type: ignore[typeddict-item]
    if data.get("EdgeDeploymentPlanArn") is not None:
        out["edge_deployment_plan_arn"] = data["EdgeDeploymentPlanArn"]
    if data.get("EdgeDeploymentPlanName") is not None:
        out["edge_deployment_plan_name"] = data["EdgeDeploymentPlanName"]
    if data.get("StageName") is not None:
        out["stage_name"] = data["StageName"]
    if data.get("DeployedStageName") is not None:
        out["deployed_stage_name"] = data["DeployedStageName"]
    if data.get("DeviceFleetName") is not None:
        out["device_fleet_name"] = data["DeviceFleetName"]
    if data.get("DeviceName") is not None:
        out["device_name"] = data["DeviceName"]
    if data.get("DeviceArn") is not None:
        out["device_arn"] = data["DeviceArn"]
    if data.get("DeviceDeploymentStatus") is not None:
        import capo_sagemaker.types.device_deployment_status

        out["device_deployment_status"] = (
            capo_sagemaker.types.device_deployment_status._deserialize_aws_json_1_1(
                data["DeviceDeploymentStatus"]
            )
        )
    if data.get("DeviceDeploymentStatusMessage") is not None:
        out["device_deployment_status_message"] = data["DeviceDeploymentStatusMessage"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DeploymentStartTime") is not None:
        import capo_sagemaker.types.timestamp

        out["deployment_start_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["DeploymentStartTime"]
            )
        )
    return out
