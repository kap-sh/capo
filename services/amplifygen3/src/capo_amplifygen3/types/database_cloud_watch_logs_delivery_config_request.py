"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DatabaseCloudWatchLogsDeliveryConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.database_cloud_watch_logs_delivery_status
    import capo_amplifygen3.types.sampling_percentage


class DatabaseCloudWatchLogsDeliveryConfigRequest(TypedDict, closed=True):
    status: "capo_amplifygen3.types.database_cloud_watch_logs_delivery_status.DatabaseCloudWatchLogsDeliveryStatus"
    """<p>Specifies whether to deliver database logs to CloudWatch Logs.</p>"""
    sampling_rate: NotRequired[
        "capo_amplifygen3.types.sampling_percentage.SamplingPercentage"
    ]
    """<p>The percentage of database log lines to deliver to CloudWatch Logs. When Status is ENABLED, specify a value from 1 to 100. When Status is DISABLED, omit this or specify 0. If you omit this, the stored rate is used, or 100 if no rate is stored.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DatabaseCloudWatchLogsDeliveryConfigRequest) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.database_cloud_watch_logs_delivery_status

    out["Status"] = (
        capo_amplifygen3.types.database_cloud_watch_logs_delivery_status._serialize_json(
            value["status"]
        )
    )
    if "sampling_rate" in value:
        out["SamplingRate"] = value["sampling_rate"]
    return out
