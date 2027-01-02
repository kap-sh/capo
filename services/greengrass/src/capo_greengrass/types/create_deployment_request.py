"""Generated from Smithy shape ``com.amazonaws.greengrass#CreateDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string
    import capo_greengrass.types.deployment_type


class CreateDeploymentRequest(TypedDict, closed=True):
    amzn_client_token: NotRequired["capo_greengrass.types.__string.__string"]
    """A client token used to correlate requests and responses."""
    deployment_id: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the deployment if you wish to redeploy a previous deployment."""
    deployment_type: NotRequired["capo_greengrass.types.deployment_type.DeploymentType"]
    """The type of deployment. When used for ''CreateDeployment'', only ''NewDeployment'' and ''Redeployment'' are valid."""
    group_id: "capo_greengrass.types.__string.__string"
    """The ID of the Greengrass group."""
    group_version_id: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the group version to be deployed."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDeploymentRequest) -> dict:
    out: dict = {}
    if "deployment_id" in value:
        out["DeploymentId"] = value["deployment_id"]
    if "deployment_type" in value:
        import capo_greengrass.types.deployment_type

        out["DeploymentType"] = capo_greengrass.types.deployment_type._serialize_json(
            value["deployment_type"]
        )
    if "group_version_id" in value:
        out["GroupVersionId"] = value["group_version_id"]
    return out
