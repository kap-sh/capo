"""Generated from Smithy shape ``com.amazonaws.greengrass#GetDeploymentStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string
    import capo_greengrass.types.deployment_type
    import capo_greengrass.types.error_details


class GetDeploymentStatusResponse(TypedDict, closed=True):
    deployment_status: NotRequired["capo_greengrass.types.__string.__string"]
    """The status of the deployment: ''InProgress'', ''Building'', ''Success'', or ''Failure''."""
    deployment_type: NotRequired["capo_greengrass.types.deployment_type.DeploymentType"]
    """The type of the deployment."""
    error_details: NotRequired["capo_greengrass.types.error_details.ErrorDetails"]
    """Error details"""
    error_message: NotRequired["capo_greengrass.types.__string.__string"]
    """Error message"""
    updated_at: NotRequired["capo_greengrass.types.__string.__string"]
    """The time, in milliseconds since the epoch, when the deployment status was updated."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDeploymentStatusResponse:
    out: GetDeploymentStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeploymentStatus") is not None:
        out["deployment_status"] = data["DeploymentStatus"]
    if data.get("DeploymentType") is not None:
        import capo_greengrass.types.deployment_type

        out["deployment_type"] = (
            capo_greengrass.types.deployment_type._deserialize_json(
                data["DeploymentType"]
            )
        )
    if data.get("ErrorDetails") is not None:
        import capo_greengrass.types.error_details

        out["error_details"] = capo_greengrass.types.error_details._deserialize_json(
            data["ErrorDetails"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("UpdatedAt") is not None:
        out["updated_at"] = data["UpdatedAt"]
    return out
