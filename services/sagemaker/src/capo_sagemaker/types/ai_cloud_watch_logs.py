"""Generated from Smithy shape ``com.amazonaws.sagemaker#AICloudWatchLogs``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string


class AICloudWatchLogs(TypedDict, closed=True):
    log_group_arn: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the CloudWatch log group.</p>"""
    log_stream_name: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The name of the CloudWatch log stream.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AICloudWatchLogs:
    out: AICloudWatchLogs = {}  # type: ignore[typeddict-item]
    if data.get("LogGroupArn") is not None:
        out["log_group_arn"] = data["LogGroupArn"]
    if data.get("LogStreamName") is not None:
        out["log_stream_name"] = data["LogStreamName"]
    return out
