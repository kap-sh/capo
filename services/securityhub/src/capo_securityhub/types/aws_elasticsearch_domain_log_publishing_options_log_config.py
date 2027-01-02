"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElasticsearchDomainLogPublishingOptionsLogConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean
    import capo_securityhub.types.non_empty_string


class AwsElasticsearchDomainLogPublishingOptionsLogConfig(TypedDict, closed=True):
    cloud_watch_logs_log_group_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the CloudWatch Logs group to publish the logs to.</p>"""
    enabled: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether the log publishing is enabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElasticsearchDomainLogPublishingOptionsLogConfig) -> dict:
    out: dict = {}
    if "cloud_watch_logs_log_group_arn" in value:
        out["CloudWatchLogsLogGroupArn"] = value["cloud_watch_logs_log_group_arn"]
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsElasticsearchDomainLogPublishingOptionsLogConfig:
    out: AwsElasticsearchDomainLogPublishingOptionsLogConfig = {}  # type: ignore[typeddict-item]
    if data.get("CloudWatchLogsLogGroupArn") is not None:
        out["cloud_watch_logs_log_group_arn"] = data["CloudWatchLogsLogGroupArn"]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    return out
