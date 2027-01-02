"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#LogEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.event_message
    import capo_cloudwatch_logs.types.timestamp


class LogEvent(TypedDict, closed=True):
    timestamp: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The time stamp of the log event.</p>"""
    message: NotRequired["capo_cloudwatch_logs.types.event_message.EventMessage"]
    """<p>The message content of the log event.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LogEvent:
    out: LogEvent = {}  # type: ignore[typeddict-item]
    if data.get("timestamp") is not None:
        out["timestamp"] = data["timestamp"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
