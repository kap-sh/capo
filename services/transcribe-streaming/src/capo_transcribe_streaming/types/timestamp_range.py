"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#TimestampRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.long


class TimestampRange(TypedDict, closed=True):
    begin_offset_millis: NotRequired["capo_transcribe_streaming.types.long.Long"]
    """<p>The time, in milliseconds, from the beginning of the audio stream to the start of the category match.</p>"""
    end_offset_millis: NotRequired["capo_transcribe_streaming.types.long.Long"]
    """<p>The time, in milliseconds, from the beginning of the audio stream to the end of the category match.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TimestampRange:
    out: TimestampRange = {}  # type: ignore[typeddict-item]
    if data.get("BeginOffsetMillis") is not None:
        out["begin_offset_millis"] = data["BeginOffsetMillis"]
    if data.get("EndOffsetMillis") is not None:
        out["end_offset_millis"] = data["EndOffsetMillis"]
    return out
