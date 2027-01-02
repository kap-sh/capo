"""Generated from Smithy shape ``com.amazonaws.ivs#StreamSessionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs.types.boolean
    import capo_ivs.types.stream_id
    import capo_ivs.types.time


class StreamSessionSummary(TypedDict, closed=True):
    stream_id: NotRequired["capo_ivs.types.stream_id.StreamId"]
    """<p>Unique identifier for a live or previously live stream in the specified channel.</p>"""
    start_time: NotRequired["capo_ivs.types.time.Time"]
    """<p>Time when the channel went live. This is an ISO 8601 timestamp; <i>note that this is returned as a string</i>.</p>"""
    end_time: NotRequired["capo_ivs.types.time.Time"]
    """<p>Time when the channel went offline. This is an ISO 8601 timestamp; <i>note that this is returned as a string</i>. For live streams, this is <code>NULL</code>.</p>"""
    has_error_event: "capo_ivs.types.boolean.Boolean"
    """<p>If <code>true</code>, this stream encountered a quota breach or failure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StreamSessionSummary:
    out: StreamSessionSummary = {}  # type: ignore[typeddict-item]
    if data.get("streamId") is not None:
        out["stream_id"] = data["streamId"]
    if data.get("startTime") is not None:
        import capo_ivs.types.time

        out["start_time"] = capo_ivs.types.time._deserialize_json(data["startTime"])
    if data.get("endTime") is not None:
        import capo_ivs.types.time

        out["end_time"] = capo_ivs.types.time._deserialize_json(data["endTime"])
    if data.get("hasErrorEvent") is not None:
        out["has_error_event"] = data["hasErrorEvent"]
    else:
        out["has_error_event"] = False
    return out
