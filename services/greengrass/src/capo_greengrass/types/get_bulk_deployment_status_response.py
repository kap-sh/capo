"""Generated from Smithy shape ``com.amazonaws.greengrass#GetBulkDeploymentStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string
    import capo_greengrass.types.bulk_deployment_metrics
    import capo_greengrass.types.bulk_deployment_status
    import capo_greengrass.types.error_details
    import capo_greengrass.types.tags


class GetBulkDeploymentStatusResponse(TypedDict, closed=True):
    bulk_deployment_metrics: NotRequired[
        "capo_greengrass.types.bulk_deployment_metrics.BulkDeploymentMetrics"
    ]
    """Relevant metrics on input records processed during bulk deployment."""
    bulk_deployment_status: NotRequired[
        "capo_greengrass.types.bulk_deployment_status.BulkDeploymentStatus"
    ]
    """The status of the bulk deployment."""
    created_at: NotRequired["capo_greengrass.types.__string.__string"]
    """The time, in ISO format, when the deployment was created."""
    error_details: NotRequired["capo_greengrass.types.error_details.ErrorDetails"]
    """Error details"""
    error_message: NotRequired["capo_greengrass.types.__string.__string"]
    """Error message"""
    tags: NotRequired["capo_greengrass.types.tags.Tags"]
    """Tag(s) attached to the resource arn."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBulkDeploymentStatusResponse:
    out: GetBulkDeploymentStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("BulkDeploymentMetrics") is not None:
        import capo_greengrass.types.bulk_deployment_metrics

        out["bulk_deployment_metrics"] = (
            capo_greengrass.types.bulk_deployment_metrics._deserialize_json(
                data["BulkDeploymentMetrics"]
            )
        )
    if data.get("BulkDeploymentStatus") is not None:
        import capo_greengrass.types.bulk_deployment_status

        out["bulk_deployment_status"] = (
            capo_greengrass.types.bulk_deployment_status._deserialize_json(
                data["BulkDeploymentStatus"]
            )
        )
    if data.get("CreatedAt") is not None:
        out["created_at"] = data["CreatedAt"]
    if data.get("ErrorDetails") is not None:
        import capo_greengrass.types.error_details

        out["error_details"] = capo_greengrass.types.error_details._deserialize_json(
            data["ErrorDetails"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("tags") is not None:
        import capo_greengrass.types.tags

        out["tags"] = capo_greengrass.types.tags._deserialize_json(data["tags"])
    return out
