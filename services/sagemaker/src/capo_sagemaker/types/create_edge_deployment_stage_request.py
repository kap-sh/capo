"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateEdgeDeploymentStageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.deployment_stages
    import capo_sagemaker.types.entity_name


class CreateEdgeDeploymentStageRequest(TypedDict, closed=True):
    edge_deployment_plan_name: NotRequired[
        "capo_sagemaker.types.entity_name.EntityName"
    ]
    """<p>The name of the edge deployment plan.</p>"""
    stages: NotRequired["capo_sagemaker.types.deployment_stages.DeploymentStages"]
    """<p>List of stages to be added to the edge deployment plan.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateEdgeDeploymentStageRequest) -> dict:
    out: dict = {}
    if "edge_deployment_plan_name" in value:
        out["EdgeDeploymentPlanName"] = value["edge_deployment_plan_name"]
    if "stages" in value:
        import capo_sagemaker.types.deployment_stages

        out["Stages"] = capo_sagemaker.types.deployment_stages._serialize_aws_json_1_1(
            value["stages"]
        )
    return out
