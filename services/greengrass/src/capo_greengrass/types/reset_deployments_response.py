"""Generated from Smithy shape ``com.amazonaws.greengrass#ResetDeploymentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class ResetDeploymentsResponse(TypedDict, closed=True):
    deployment_arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the deployment."""
    deployment_id: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the deployment."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResetDeploymentsResponse:
    out: ResetDeploymentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeploymentArn") is not None:
        out["deployment_arn"] = data["DeploymentArn"]
    if data.get("DeploymentId") is not None:
        out["deployment_id"] = data["DeploymentId"]
    return out
