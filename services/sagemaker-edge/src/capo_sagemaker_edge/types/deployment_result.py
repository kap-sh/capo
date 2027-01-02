"""Generated from Smithy shape ``com.amazonaws.sagemakeredge#DeploymentResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_edge.types.deployment_models
    import capo_sagemaker_edge.types.entity_name
    import capo_sagemaker_edge.types.string
    import capo_sagemaker_edge.types.timestamp


class DeploymentResult(TypedDict, closed=True):
    deployment_name: NotRequired["capo_sagemaker_edge.types.entity_name.EntityName"]
    """<p>The name and unique ID of the deployment.</p>"""
    deployment_status: NotRequired["capo_sagemaker_edge.types.entity_name.EntityName"]
    """<p>Returns the bucket error code.</p>"""
    deployment_status_message: NotRequired["capo_sagemaker_edge.types.string.String"]
    """<p>Returns the detailed error message.</p>"""
    deployment_start_time: NotRequired["capo_sagemaker_edge.types.timestamp.Timestamp"]
    """<p>The timestamp of when the deployment was started on the agent.</p>"""
    deployment_end_time: NotRequired["capo_sagemaker_edge.types.timestamp.Timestamp"]
    """<p>The timestamp of when the deployment was ended, and the agent got the deployment results.</p>"""
    deployment_models: NotRequired[
        "capo_sagemaker_edge.types.deployment_models.DeploymentModels"
    ]
    """<p>Returns a list of models deployed on the agent.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentResult) -> dict:
    out: dict = {}
    if "deployment_name" in value:
        out["DeploymentName"] = value["deployment_name"]
    if "deployment_status" in value:
        out["DeploymentStatus"] = value["deployment_status"]
    if "deployment_status_message" in value:
        out["DeploymentStatusMessage"] = value["deployment_status_message"]
    if "deployment_start_time" in value:
        import capo_sagemaker_edge.types.timestamp

        out["DeploymentStartTime"] = (
            capo_sagemaker_edge.types.timestamp._serialize_json(
                value["deployment_start_time"]
            )
        )
    if "deployment_end_time" in value:
        import capo_sagemaker_edge.types.timestamp

        out["DeploymentEndTime"] = capo_sagemaker_edge.types.timestamp._serialize_json(
            value["deployment_end_time"]
        )
    if "deployment_models" in value:
        import capo_sagemaker_edge.types.deployment_models

        out["DeploymentModels"] = (
            capo_sagemaker_edge.types.deployment_models._serialize_json(
                value["deployment_models"]
            )
        )
    return out
