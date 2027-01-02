"""Generated from Smithy shape ``com.amazonaws.codedeploy#GetDeploymentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.deployment_id


class GetDeploymentInput(TypedDict, closed=True):
    deployment_id: "capo_codedeploy.types.deployment_id.DeploymentId"
    """<p> The unique ID of a deployment associated with the user or Amazon Web Services account. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetDeploymentInput) -> dict:
    out: dict = {}
    out["deploymentId"] = value["deployment_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetDeploymentInput) -> dict:
    out: dict = {}
    out["deploymentId"] = value["deployment_id"]
    return out
