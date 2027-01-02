"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeEdgeDeploymentPlanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.deployment_stage_status_summaries
    import capo_sagemaker.types.edge_deployment_model_configs
    import capo_sagemaker.types.edge_deployment_plan_arn
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.integer
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.timestamp


class DescribeEdgeDeploymentPlanResponse(TypedDict, closed=True):
    edge_deployment_plan_arn: NotRequired[
        "capo_sagemaker.types.edge_deployment_plan_arn.EdgeDeploymentPlanArn"
    ]
    """<p>The ARN of edge deployment plan.</p>"""
    edge_deployment_plan_name: NotRequired[
        "capo_sagemaker.types.entity_name.EntityName"
    ]
    """<p>The name of the edge deployment plan.</p>"""
    model_configs: NotRequired[
        "capo_sagemaker.types.edge_deployment_model_configs.EdgeDeploymentModelConfigs"
    ]
    """<p>List of models associated with the edge deployment plan.</p>"""
    device_fleet_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The device fleet used for this edge deployment plan.</p>"""
    edge_deployment_success: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The number of edge devices with the successful deployment.</p>"""
    edge_deployment_pending: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The number of edge devices yet to pick up deployment, or in progress.</p>"""
    edge_deployment_failed: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The number of edge devices that failed the deployment.</p>"""
    stages: NotRequired[
        "capo_sagemaker.types.deployment_stage_status_summaries.DeploymentStageStatusSummaries"
    ]
    """<p>List of stages in the edge deployment plan.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>Token to use when calling the next set of stages in the edge deployment plan.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the edge deployment plan was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the edge deployment plan was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEdgeDeploymentPlanResponse:
    out: DescribeEdgeDeploymentPlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("EdgeDeploymentPlanArn") is not None:
        out["edge_deployment_plan_arn"] = data["EdgeDeploymentPlanArn"]
    if data.get("EdgeDeploymentPlanName") is not None:
        out["edge_deployment_plan_name"] = data["EdgeDeploymentPlanName"]
    if data.get("ModelConfigs") is not None:
        import capo_sagemaker.types.edge_deployment_model_configs

        out["model_configs"] = (
            capo_sagemaker.types.edge_deployment_model_configs._deserialize_aws_json_1_1(
                data["ModelConfigs"]
            )
        )
    if data.get("DeviceFleetName") is not None:
        out["device_fleet_name"] = data["DeviceFleetName"]
    if data.get("EdgeDeploymentSuccess") is not None:
        out["edge_deployment_success"] = data["EdgeDeploymentSuccess"]
    if data.get("EdgeDeploymentPending") is not None:
        out["edge_deployment_pending"] = data["EdgeDeploymentPending"]
    if data.get("EdgeDeploymentFailed") is not None:
        out["edge_deployment_failed"] = data["EdgeDeploymentFailed"]
    if data.get("Stages") is not None:
        import capo_sagemaker.types.deployment_stage_status_summaries

        out["stages"] = (
            capo_sagemaker.types.deployment_stage_status_summaries._deserialize_aws_json_1_1(
                data["Stages"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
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
