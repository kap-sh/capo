"""Generated from Smithy shape ``com.amazonaws.sagemaker#EdgeDeploymentStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.integer
    import capo_sagemaker.types.stage_status
    import capo_sagemaker.types.string
    import capo_sagemaker.types.timestamp


class EdgeDeploymentStatus(TypedDict, closed=True):
    stage_status: NotRequired["capo_sagemaker.types.stage_status.StageStatus"]
    """<p>The general status of the current stage.</p>"""
    edge_deployment_success_in_stage: NotRequired[
        "capo_sagemaker.types.integer.Integer"
    ]
    """<p>The number of edge devices with the successful deployment in the current stage.</p>"""
    edge_deployment_pending_in_stage: NotRequired[
        "capo_sagemaker.types.integer.Integer"
    ]
    """<p>The number of edge devices yet to pick up the deployment in current stage, or in progress.</p>"""
    edge_deployment_failed_in_stage: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>The number of edge devices that failed the deployment in current stage.</p>"""
    edge_deployment_status_message: NotRequired["capo_sagemaker.types.string.String"]
    """<p>A detailed message about deployment status in current stage.</p>"""
    edge_deployment_stage_start_time: NotRequired[
        "capo_sagemaker.types.timestamp.Timestamp"
    ]
    """<p>The time when the deployment API started.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EdgeDeploymentStatus:
    out: EdgeDeploymentStatus = {}  # type: ignore[typeddict-item]
    if data.get("StageStatus") is not None:
        import capo_sagemaker.types.stage_status

        out["stage_status"] = (
            capo_sagemaker.types.stage_status._deserialize_aws_json_1_1(
                data["StageStatus"]
            )
        )
    if data.get("EdgeDeploymentSuccessInStage") is not None:
        out["edge_deployment_success_in_stage"] = data["EdgeDeploymentSuccessInStage"]
    if data.get("EdgeDeploymentPendingInStage") is not None:
        out["edge_deployment_pending_in_stage"] = data["EdgeDeploymentPendingInStage"]
    if data.get("EdgeDeploymentFailedInStage") is not None:
        out["edge_deployment_failed_in_stage"] = data["EdgeDeploymentFailedInStage"]
    if data.get("EdgeDeploymentStatusMessage") is not None:
        out["edge_deployment_status_message"] = data["EdgeDeploymentStatusMessage"]
    if data.get("EdgeDeploymentStageStartTime") is not None:
        import capo_sagemaker.types.timestamp

        out["edge_deployment_stage_start_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["EdgeDeploymentStageStartTime"]
            )
        )
    return out
