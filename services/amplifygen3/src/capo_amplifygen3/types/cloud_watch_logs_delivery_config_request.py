"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CloudWatchLogsDeliveryConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.cloud_watch_logs_delivery_status
    import capo_amplifygen3.types.sampling_percentage


class CloudWatchLogsDeliveryConfigRequest(TypedDict, closed=True):
    status: "capo_amplifygen3.types.cloud_watch_logs_delivery_status.CloudWatchLogsDeliveryStatus"
    """<p>The status of the resource.</p>"""
    sampling_rate: NotRequired[
        "capo_amplifygen3.types.sampling_percentage.SamplingPercentage"
    ]
    """<p>The percentage of requests to log.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CloudWatchLogsDeliveryConfigRequest) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.cloud_watch_logs_delivery_status

    out["Status"] = (
        capo_amplifygen3.types.cloud_watch_logs_delivery_status._serialize_json(
            value["status"]
        )
    )
    if "sampling_rate" in value:
        out["SamplingRate"] = value["sampling_rate"]
    return out
