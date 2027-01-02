"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#LiveTailSessionLogEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.event_message
    import capo_cloudwatch_logs.types.log_group_identifier
    import capo_cloudwatch_logs.types.log_stream_name
    import capo_cloudwatch_logs.types.timestamp


class LiveTailSessionLogEvent(TypedDict, closed=True):
    log_stream_name: NotRequired[
        "capo_cloudwatch_logs.types.log_stream_name.LogStreamName"
    ]
    """<p>The name of the log stream that ingested this log event.</p>"""
    log_group_identifier: NotRequired[
        "capo_cloudwatch_logs.types.log_group_identifier.LogGroupIdentifier"
    ]
    """<p>The name or ARN of the log group that ingested this log event.</p>"""
    message: NotRequired["capo_cloudwatch_logs.types.event_message.EventMessage"]
    """<p>The log event message text.</p>"""
    timestamp: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The timestamp specifying when this log event was created.</p>"""
    ingestion_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The timestamp specifying when this log event was ingested into the log group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LiveTailSessionLogEvent:
    out: LiveTailSessionLogEvent = {}  # type: ignore[typeddict-item]
    if data.get("logStreamName") is not None:
        out["log_stream_name"] = data["logStreamName"]
    if data.get("logGroupIdentifier") is not None:
        out["log_group_identifier"] = data["logGroupIdentifier"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("timestamp") is not None:
        out["timestamp"] = data["timestamp"]
    if data.get("ingestionTime") is not None:
        out["ingestion_time"] = data["ingestionTime"]
    return out
