"""Generated from Smithy shape ``com.amazonaws.mediapackage#CreateHarvestJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__string
    import capo_mediapackage.types.s3_destination


class CreateHarvestJobRequest(TypedDict, closed=True):
    end_time: NotRequired["capo_mediapackage.types.__string.__string"]
    """The end of the time-window which will be harvested"""
    id: NotRequired["capo_mediapackage.types.__string.__string"]
    """The ID of the HarvestJob. The ID must be unique within the region and it cannot be changed after the HarvestJob is submitted"""
    origin_endpoint_id: NotRequired["capo_mediapackage.types.__string.__string"]
    """The ID of the OriginEndpoint that the HarvestJob will harvest from. This cannot be changed after the HarvestJob is submitted."""
    s3_destination: NotRequired["capo_mediapackage.types.s3_destination.S3Destination"]
    start_time: NotRequired["capo_mediapackage.types.__string.__string"]
    """The start of the time-window which will be harvested"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateHarvestJobRequest) -> dict:
    out: dict = {}
    if "end_time" in value:
        out["endTime"] = value["end_time"]
    if "id" in value:
        out["id"] = value["id"]
    if "origin_endpoint_id" in value:
        out["originEndpointId"] = value["origin_endpoint_id"]
    if "s3_destination" in value:
        import capo_mediapackage.types.s3_destination

        out["s3Destination"] = capo_mediapackage.types.s3_destination._serialize_json(
            value["s3_destination"]
        )
    if "start_time" in value:
        out["startTime"] = value["start_time"]
    return out
