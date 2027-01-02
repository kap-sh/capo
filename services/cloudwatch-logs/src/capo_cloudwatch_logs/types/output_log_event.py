"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#OutputLogEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.event_message
    import capo_cloudwatch_logs.types.timestamp


class OutputLogEvent(TypedDict, closed=True):
    timestamp: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The time the event occurred, expressed as the number of milliseconds after <code>Jan 1, 1970 00:00:00 UTC</code>.</p>"""
    message: NotRequired["capo_cloudwatch_logs.types.event_message.EventMessage"]
    """<p>The data contained in the log event.</p>"""
    ingestion_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The time the event was ingested, expressed as the number of milliseconds after <code>Jan 1, 1970 00:00:00 UTC</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OutputLogEvent:
    out: OutputLogEvent = {}  # type: ignore[typeddict-item]
    if data.get("timestamp") is not None:
        out["timestamp"] = data["timestamp"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("ingestionTime") is not None:
        out["ingestion_time"] = data["ingestionTime"]
    return out
