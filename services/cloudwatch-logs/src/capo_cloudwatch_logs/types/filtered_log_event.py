"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#FilteredLogEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.event_id
    import capo_cloudwatch_logs.types.event_message
    import capo_cloudwatch_logs.types.log_stream_name
    import capo_cloudwatch_logs.types.timestamp


class FilteredLogEvent(TypedDict, closed=True):
    log_stream_name: NotRequired[
        "capo_cloudwatch_logs.types.log_stream_name.LogStreamName"
    ]
    """<p>The name of the log stream to which this event belongs.</p>"""
    timestamp: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The time the event occurred, expressed as the number of milliseconds after <code>Jan 1, 1970 00:00:00 UTC</code>.</p>"""
    message: NotRequired["capo_cloudwatch_logs.types.event_message.EventMessage"]
    """<p>The data contained in the log event.</p>"""
    ingestion_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The time the event was ingested, expressed as the number of milliseconds after <code>Jan 1, 1970 00:00:00 UTC</code>.</p>"""
    event_id: NotRequired["capo_cloudwatch_logs.types.event_id.EventId"]
    """<p>The ID of the event.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FilteredLogEvent:
    out: FilteredLogEvent = {}  # type: ignore[typeddict-item]
    if data.get("logStreamName") is not None:
        out["log_stream_name"] = data["logStreamName"]
    if data.get("timestamp") is not None:
        out["timestamp"] = data["timestamp"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("ingestionTime") is not None:
        out["ingestion_time"] = data["ingestionTime"]
    if data.get("eventId") is not None:
        out["event_id"] = data["eventId"]
    return out
