"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CloudWatchLogsDeliveryConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.cloud_watch_logs_delivery_status
    import capo_amplifygen3.types.sampling_percentage


class CloudWatchLogsDeliveryConfig(TypedDict, closed=True):
    status: "capo_amplifygen3.types.cloud_watch_logs_delivery_status.CloudWatchLogsDeliveryStatus"
    """<p>The status of the resource.</p>"""
    sampling_rate: NotRequired[
        "capo_amplifygen3.types.sampling_percentage.SamplingPercentage"
    ]
    """<p>The percentage of requests to log.</p>"""
    log_group_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log group.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CloudWatchLogsDeliveryConfig) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.cloud_watch_logs_delivery_status

    out["Status"] = (
        capo_amplifygen3.types.cloud_watch_logs_delivery_status.serialize_json(
            value["status"]
        )
    )
    if "sampling_rate" in value:
        out["SamplingRate"] = value["sampling_rate"]
    if "log_group_arn" in value:
        out["LogGroupArn"] = value["log_group_arn"]
    return out


def deserialize_json(data: dict) -> CloudWatchLogsDeliveryConfig:
    out: CloudWatchLogsDeliveryConfig = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.cloud_watch_logs_delivery_status

        out["status"] = (
            capo_amplifygen3.types.cloud_watch_logs_delivery_status.deserialize_json(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.cloud_watch_logs_delivery_status.CloudWatchLogsDeliveryStatus",
            "",
        )
    if data.get("SamplingRate") is not None:
        out["sampling_rate"] = data["SamplingRate"]
    if data.get("LogGroupArn") is not None:
        out["log_group_arn"] = data["LogGroupArn"]
    return out
