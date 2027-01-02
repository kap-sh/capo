"""Generated from Smithy shape ``com.amazonaws.sagemakeredge#SendHeartbeatRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_edge.types.deployment_result
    import capo_sagemaker_edge.types.device_fleet_name
    import capo_sagemaker_edge.types.device_name
    import capo_sagemaker_edge.types.edge_metrics
    import capo_sagemaker_edge.types.models
    import capo_sagemaker_edge.types.version


class SendHeartbeatRequest(TypedDict, closed=True):
    agent_metrics: NotRequired["capo_sagemaker_edge.types.edge_metrics.EdgeMetrics"]
    """<p>For internal use. Returns a list of SageMaker Edge Manager agent operating metrics.</p>"""
    models: NotRequired["capo_sagemaker_edge.types.models.Models"]
    """<p>Returns a list of models deployed on the the device.</p>"""
    agent_version: NotRequired["capo_sagemaker_edge.types.version.Version"]
    """<p>Returns the version of the agent.</p>"""
    device_name: NotRequired["capo_sagemaker_edge.types.device_name.DeviceName"]
    """<p>The unique name of the device.</p>"""
    device_fleet_name: NotRequired[
        "capo_sagemaker_edge.types.device_fleet_name.DeviceFleetName"
    ]
    """<p>The name of the fleet that the device belongs to.</p>"""
    deployment_result: NotRequired[
        "capo_sagemaker_edge.types.deployment_result.DeploymentResult"
    ]
    """<p>Returns the result of a deployment on the device.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SendHeartbeatRequest) -> dict:
    out: dict = {}
    if "agent_metrics" in value:
        import capo_sagemaker_edge.types.edge_metrics

        out["AgentMetrics"] = capo_sagemaker_edge.types.edge_metrics._serialize_json(
            value["agent_metrics"]
        )
    if "models" in value:
        import capo_sagemaker_edge.types.models

        out["Models"] = capo_sagemaker_edge.types.models._serialize_json(
            value["models"]
        )
    if "agent_version" in value:
        out["AgentVersion"] = value["agent_version"]
    if "device_name" in value:
        out["DeviceName"] = value["device_name"]
    if "device_fleet_name" in value:
        out["DeviceFleetName"] = value["device_fleet_name"]
    if "deployment_result" in value:
        import capo_sagemaker_edge.types.deployment_result

        out["DeploymentResult"] = (
            capo_sagemaker_edge.types.deployment_result._serialize_json(
                value["deployment_result"]
            )
        )
    return out
