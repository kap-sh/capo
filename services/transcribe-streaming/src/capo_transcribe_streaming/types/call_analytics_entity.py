"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#CallAnalyticsEntity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.confidence
    import capo_transcribe_streaming.types.long
    import capo_transcribe_streaming.types.string


class CallAnalyticsEntity(TypedDict, closed=True):
    begin_offset_millis: NotRequired["capo_transcribe_streaming.types.long.Long"]
    """<p>The time, in milliseconds, from the beginning of the audio stream to the start of the identified entity.</p>"""
    end_offset_millis: NotRequired["capo_transcribe_streaming.types.long.Long"]
    """<p>The time, in milliseconds, from the beginning of the audio stream to the end of the identified entity.</p>"""
    category: NotRequired["capo_transcribe_streaming.types.string.String"]
    """<p>The category of information identified. For example, <code>PII</code>.</p>"""
    type: NotRequired["capo_transcribe_streaming.types.string.String"]
    """<p>The type of PII identified. For example, <code>NAME</code> or <code>CREDIT_DEBIT_NUMBER</code>.</p>"""
    content: NotRequired["capo_transcribe_streaming.types.string.String"]
    """<p>The word or words that represent the identified entity.</p>"""
    confidence: NotRequired["capo_transcribe_streaming.types.confidence.Confidence"]
    """<p>The confidence score associated with the identification of an entity in your transcript.</p> <p>Confidence scores are values between 0 and 1. A larger value indicates a higher probability that the identified entity correctly matches the entity spoken in your media.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CallAnalyticsEntity:
    out: CallAnalyticsEntity = {}  # type: ignore[typeddict-item]
    if data.get("BeginOffsetMillis") is not None:
        out["begin_offset_millis"] = data["BeginOffsetMillis"]
    if data.get("EndOffsetMillis") is not None:
        out["end_offset_millis"] = data["EndOffsetMillis"]
    if data.get("Category") is not None:
        out["category"] = data["Category"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out
