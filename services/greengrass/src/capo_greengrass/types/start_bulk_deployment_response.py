"""Generated from Smithy shape ``com.amazonaws.greengrass#StartBulkDeploymentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class StartBulkDeploymentResponse(TypedDict, closed=True):
    bulk_deployment_arn: NotRequired["capo_greengrass.types.__string.__string"]
    """The ARN of the bulk deployment."""
    bulk_deployment_id: NotRequired["capo_greengrass.types.__string.__string"]
    """The ID of the bulk deployment."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartBulkDeploymentResponse:
    out: StartBulkDeploymentResponse = {}  # type: ignore[typeddict-item]
    if data.get("BulkDeploymentArn") is not None:
        out["bulk_deployment_arn"] = data["BulkDeploymentArn"]
    if data.get("BulkDeploymentId") is not None:
        out["bulk_deployment_id"] = data["BulkDeploymentId"]
    return out
