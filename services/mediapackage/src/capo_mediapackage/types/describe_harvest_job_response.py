"""Generated from Smithy shape ``com.amazonaws.mediapackage#DescribeHarvestJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__string
    import capo_mediapackage.types.s3_destination
    import capo_mediapackage.types.status


class DescribeHarvestJobResponse(TypedDict, closed=True):
    arn: NotRequired["capo_mediapackage.types.__string.__string"]
    """The Amazon Resource Name (ARN) assigned to the HarvestJob."""
    channel_id: NotRequired["capo_mediapackage.types.__string.__string"]
    """The ID of the Channel that the HarvestJob will harvest from."""
    created_at: NotRequired["capo_mediapackage.types.__string.__string"]
    """The date and time the HarvestJob was submitted."""
    end_time: NotRequired["capo_mediapackage.types.__string.__string"]
    """The end of the time-window which will be harvested."""
    id: NotRequired["capo_mediapackage.types.__string.__string"]
    """The ID of the HarvestJob. The ID must be unique within the region and it cannot be changed after the HarvestJob is submitted."""
    origin_endpoint_id: NotRequired["capo_mediapackage.types.__string.__string"]
    """The ID of the OriginEndpoint that the HarvestJob will harvest from. This cannot be changed after the HarvestJob is submitted."""
    s3_destination: NotRequired["capo_mediapackage.types.s3_destination.S3Destination"]
    start_time: NotRequired["capo_mediapackage.types.__string.__string"]
    """The start of the time-window which will be harvested."""
    status: NotRequired["capo_mediapackage.types.status.Status"]
    """The current status of the HarvestJob. Consider setting up a CloudWatch Event to listen for HarvestJobs as they succeed or fail. In the event of failure, the CloudWatch Event will include an explanation of why the HarvestJob failed."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeHarvestJobResponse:
    out: DescribeHarvestJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("channelId") is not None:
        out["channel_id"] = data["channelId"]
    if data.get("createdAt") is not None:
        out["created_at"] = data["createdAt"]
    if data.get("endTime") is not None:
        out["end_time"] = data["endTime"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("originEndpointId") is not None:
        out["origin_endpoint_id"] = data["originEndpointId"]
    if data.get("s3Destination") is not None:
        import capo_mediapackage.types.s3_destination

        out["s3_destination"] = (
            capo_mediapackage.types.s3_destination._deserialize_json(
                data["s3Destination"]
            )
        )
    if data.get("startTime") is not None:
        out["start_time"] = data["startTime"]
    if data.get("status") is not None:
        import capo_mediapackage.types.status

        out["status"] = capo_mediapackage.types.status._deserialize_json(data["status"])
    return out
