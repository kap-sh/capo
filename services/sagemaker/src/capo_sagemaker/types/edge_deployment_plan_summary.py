"""Generated from Smithy shape ``com.amazonaws.sagemaker#EdgeDeploymentPlanSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.edge_deployment_plan_arn
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.integer
    import capo_sagemaker.types.timestamp


class EdgeDeploymentPlanSummary(TypedDict, closed=True):
    edge_deployment_plan_arn: NotRequired[
        "capo_sagemaker.types.edge_deployment_plan_arn.EdgeDeploymentPlanArn"
    ]
    """<p>The ARN of the edge deployment plan.</p>"""
    edge_deployment_plan_name: NotRequired[
        "capo_sagemaker.types.entity_name.EntityName"
    ]
    """<p>The name of the edge deployment plan.</p>"""
    device_fleet_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the device fleet used for the deployment. </p>"""
    edge_deployment_success: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The number of edge devices with the successful deployment.</p>"""
    edge_deployment_pending: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The number of edge devices yet to pick up the deployment, or in progress.</p>"""
    edge_deployment_failed: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The number of edge devices that failed the deployment.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the edge deployment plan was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the edge deployment plan was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EdgeDeploymentPlanSummary:
    out: EdgeDeploymentPlanSummary = {}  # type: ignore[typeddict-item]
    if data.get("EdgeDeploymentPlanArn") is not None:
        out["edge_deployment_plan_arn"] = data["EdgeDeploymentPlanArn"]
    if data.get("EdgeDeploymentPlanName") is not None:
        out["edge_deployment_plan_name"] = data["EdgeDeploymentPlanName"]
    if data.get("DeviceFleetName") is not None:
        out["device_fleet_name"] = data["DeviceFleetName"]
    if data.get("EdgeDeploymentSuccess") is not None:
        out["edge_deployment_success"] = data["EdgeDeploymentSuccess"]
    if data.get("EdgeDeploymentPending") is not None:
        out["edge_deployment_pending"] = data["EdgeDeploymentPending"]
    if data.get("EdgeDeploymentFailed") is not None:
        out["edge_deployment_failed"] = data["EdgeDeploymentFailed"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    return out
