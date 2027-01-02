"""Generated from Smithy shape ``com.amazonaws.greengrass#Deployment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string
    import capo_greengrass.types.deployment_type


class Deployment(TypedDict, closed=True):
    created_at: NotRequired["capo_greengrass.types.__string.__string"]
    """The time, in milliseconds since the epoch, when the deployment was created."""
    deployment_arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the deployment."""
    deployment_id: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the deployment."""
    deployment_type: NotRequired["capo_greengrass.types.deployment_type.DeploymentType"]
    """The type of the deployment."""
    group_arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the group for this deployment."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Deployment:
    out: Deployment = {}  # type: ignore[typeddict-item]
    if data.get("CreatedAt") is not None:
        out["created_at"] = data["CreatedAt"]
    if data.get("DeploymentArn") is not None:
        out["deployment_arn"] = data["DeploymentArn"]
    if data.get("DeploymentId") is not None:
        out["deployment_id"] = data["DeploymentId"]
    if data.get("DeploymentType") is not None:
        import capo_greengrass.types.deployment_type

        out["deployment_type"] = (
            capo_greengrass.types.deployment_type._deserialize_json(
                data["DeploymentType"]
            )
        )
    if data.get("GroupArn") is not None:
        out["group_arn"] = data["GroupArn"]
    return out
