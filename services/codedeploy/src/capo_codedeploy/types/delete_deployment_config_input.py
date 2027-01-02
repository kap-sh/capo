"""Generated from Smithy shape ``com.amazonaws.codedeploy#DeleteDeploymentConfigInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.deployment_config_name


class DeleteDeploymentConfigInput(TypedDict, closed=True):
    deployment_config_name: (
        "capo_codedeploy.types.deployment_config_name.DeploymentConfigName"
    )
    """<p>The name of a deployment configuration associated with the user or Amazon Web Services account.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteDeploymentConfigInput) -> dict:
    out: dict = {}
    out["deploymentConfigName"] = value["deployment_config_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteDeploymentConfigInput) -> dict:
    out: dict = {}
    out["deploymentConfigName"] = value["deployment_config_name"]
    return out
