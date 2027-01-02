"""Generated from Smithy shape ``com.amazonaws.fis#ExperimentTemplateCloudWatchLogsLogConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.cloud_watch_log_group_arn


class ExperimentTemplateCloudWatchLogsLogConfiguration(TypedDict, closed=True):
    log_group_arn: NotRequired[
        "capo_fis.types.cloud_watch_log_group_arn.CloudWatchLogGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the destination Amazon CloudWatch Logs log group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExperimentTemplateCloudWatchLogsLogConfiguration:
    out: ExperimentTemplateCloudWatchLogsLogConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("logGroupArn") is not None:
        out["log_group_arn"] = data["logGroupArn"]
    return out
