"""Generated from Smithy shape ``com.amazonaws.sagemakeredge#EdgeDeployment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_edge.types.definitions
    import capo_sagemaker_edge.types.deployment_type
    import capo_sagemaker_edge.types.entity_name
    import capo_sagemaker_edge.types.failure_handling_policy


class EdgeDeployment(TypedDict, closed=True):
    deployment_name: NotRequired["capo_sagemaker_edge.types.entity_name.EntityName"]
    """<p>The name and unique ID of the deployment.</p>"""
    type: NotRequired["capo_sagemaker_edge.types.deployment_type.DeploymentType"]
    """<p>The type of the deployment.</p>"""
    failure_handling_policy: NotRequired[
        "capo_sagemaker_edge.types.failure_handling_policy.FailureHandlingPolicy"
    ]
    """<p>Determines whether to rollback to previous configuration if deployment fails.</p>"""
    definitions: NotRequired["capo_sagemaker_edge.types.definitions.Definitions"]
    """<p>Returns a list of Definition objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EdgeDeployment:
    out: EdgeDeployment = {}  # type: ignore[typeddict-item]
    if data.get("DeploymentName") is not None:
        out["deployment_name"] = data["DeploymentName"]
    if data.get("Type") is not None:
        import capo_sagemaker_edge.types.deployment_type

        out["type"] = capo_sagemaker_edge.types.deployment_type._deserialize_json(
            data["Type"]
        )
    if data.get("FailureHandlingPolicy") is not None:
        import capo_sagemaker_edge.types.failure_handling_policy

        out["failure_handling_policy"] = (
            capo_sagemaker_edge.types.failure_handling_policy._deserialize_json(
                data["FailureHandlingPolicy"]
            )
        )
    if data.get("Definitions") is not None:
        import capo_sagemaker_edge.types.definitions

        out["definitions"] = capo_sagemaker_edge.types.definitions._deserialize_json(
            data["Definitions"]
        )
    return out
