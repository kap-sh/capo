"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRoute53QueryLoggingConfigDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.cloud_watch_logs_log_group_arn_config_details


class AwsRoute53QueryLoggingConfigDetails(TypedDict, closed=True):
    cloud_watch_logs_log_group_arn: NotRequired[
        "capo_securityhub.types.cloud_watch_logs_log_group_arn_config_details.CloudWatchLogsLogGroupArnConfigDetails"
    ]
    """<p> The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log group that Route 53 is publishing logs to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRoute53QueryLoggingConfigDetails) -> dict:
    out: dict = {}
    if "cloud_watch_logs_log_group_arn" in value:
        import capo_securityhub.types.cloud_watch_logs_log_group_arn_config_details

        out["CloudWatchLogsLogGroupArn"] = (
            capo_securityhub.types.cloud_watch_logs_log_group_arn_config_details._serialize_json(
                value["cloud_watch_logs_log_group_arn"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsRoute53QueryLoggingConfigDetails:
    out: AwsRoute53QueryLoggingConfigDetails = {}  # type: ignore[typeddict-item]
    if data.get("CloudWatchLogsLogGroupArn") is not None:
        import capo_securityhub.types.cloud_watch_logs_log_group_arn_config_details

        out["cloud_watch_logs_log_group_arn"] = (
            capo_securityhub.types.cloud_watch_logs_log_group_arn_config_details._deserialize_json(
                data["CloudWatchLogsLogGroupArn"]
            )
        )
    return out
