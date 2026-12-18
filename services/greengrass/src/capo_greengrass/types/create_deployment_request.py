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
def serialize_json(value: CreateDeploymentRequest) -> dict:
    out: dict = {}
    if "deployment_id" in value:
        out["DeploymentId"] = value["deployment_id"]
    if "deployment_type" in value:
        import capo_greengrass.types.deployment_type

        out["DeploymentType"] = capo_greengrass.types.deployment_type.serialize_json(
            value["deployment_type"]
        )
    if "group_version_id" in value:
        out["GroupVersionId"] = value["group_version_id"]
    return out


def deserialize_json(data: dict) -> CreateDeploymentRequest:
    out: CreateDeploymentRequest = {}  # type: ignore[typeddict-item]
    if data.get("DeploymentId") is not None:
        out["deployment_id"] = data["DeploymentId"]
    if data.get("DeploymentType") is not None:
        import capo_greengrass.types.deployment_type

        out["deployment_type"] = capo_greengrass.types.deployment_type.deserialize_json(
            data["DeploymentType"]
        )
    if data.get("GroupId") is not None:
        out["group_id"] = data["GroupId"]
    else:
        out["group_id"] = ""
    if data.get("GroupVersionId") is not None:
        out["group_version_id"] = data["GroupVersionId"]
    return out
