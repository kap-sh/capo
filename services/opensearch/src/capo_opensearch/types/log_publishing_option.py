"""Generated from Smithy shape ``com.amazonaws.opensearch#LogPublishingOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.boolean
    import capo_opensearch.types.cloud_watch_logs_log_group_arn


class LogPublishingOption(TypedDict, closed=True):
    cloud_watch_logs_log_group_arn: NotRequired[
        "capo_opensearch.types.cloud_watch_logs_log_group_arn.CloudWatchLogsLogGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the CloudWatch Logs group to publish logs to.</p>"""
    enabled: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>Whether the log should be published.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LogPublishingOption) -> dict:
    out: dict = {}
    if "cloud_watch_logs_log_group_arn" in value:
        out["CloudWatchLogsLogGroupArn"] = value["cloud_watch_logs_log_group_arn"]
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    return out


def _deserialize_json(data: dict) -> LogPublishingOption:
    out: LogPublishingOption = {}  # type: ignore[typeddict-item]
    if data.get("CloudWatchLogsLogGroupArn") is not None:
        out["cloud_watch_logs_log_group_arn"] = data["CloudWatchLogsLogGroupArn"]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    return out
