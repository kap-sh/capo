"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DatabaseCloudWatchLogsDeliveryConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.database_cloud_watch_logs_delivery_status
    import capo_amplifygen3.types.sampling_percentage


class DatabaseCloudWatchLogsDeliveryConfig(TypedDict, closed=True):
    status: "capo_amplifygen3.types.database_cloud_watch_logs_delivery_status.DatabaseCloudWatchLogsDeliveryStatus"
    """<p>Specifies whether database logs are delivered to CloudWatch Logs.</p>"""
    sampling_rate: NotRequired[
        "capo_amplifygen3.types.sampling_percentage.SamplingPercentage"
    ]
    """<p>The percentage of database log lines that are delivered to CloudWatch Logs, from 0 to 100. Absent when no rate is stored, in which case 100% of the lines are delivered.</p>"""
    log_group_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log group that receives the database logs. Present while delivery is ENABLED.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DatabaseCloudWatchLogsDeliveryConfig:
    out: DatabaseCloudWatchLogsDeliveryConfig = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.database_cloud_watch_logs_delivery_status

        out["status"] = (
            capo_amplifygen3.types.database_cloud_watch_logs_delivery_status._deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.database_cloud_watch_logs_delivery_status.DatabaseCloudWatchLogsDeliveryStatus",
            "",
        )
    if data.get("SamplingRate") is not None:
        out["sampling_rate"] = data["SamplingRate"]
    if data.get("LogGroupArn") is not None:
        out["log_group_arn"] = data["LogGroupArn"]
    return out
