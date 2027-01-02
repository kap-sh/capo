"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateCloudWatchLogsLogConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_fis.types.cloud_watch_log_group_arn


class ExperimentTemplateCloudWatchLogsLogConfigurationInput(TypedDict, closed=True):
    log_group_arn: "capo_fis.types.cloud_watch_log_group_arn.CloudWatchLogGroupArn"
    """<p>The Amazon Resource Name (ARN) of the destination Amazon CloudWatch Logs log group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: ExperimentTemplateCloudWatchLogsLogConfigurationInput,
) -> dict:
    out: dict = {}
    out["logGroupArn"] = value["log_group_arn"]
    return out
