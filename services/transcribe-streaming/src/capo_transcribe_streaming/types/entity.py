"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#Entity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.confidence
    import capo_transcribe_streaming.types.double
    import capo_transcribe_streaming.types.string


class Entity(TypedDict, closed=True):
    start_time: "capo_transcribe_streaming.types.double.Double"
    """<p>The start time of the utterance that was identified as PII in seconds, with millisecond precision (e.g., 1.056)</p>"""
    end_time: "capo_transcribe_streaming.types.double.Double"
    """<p>The end time of the utterance that was identified as PII in seconds, with millisecond precision (e.g., 1.056)</p>"""
    category: NotRequired["capo_transcribe_streaming.types.string.String"]
    """<p>The category of information identified. The only category is <code>PII</code>.</p>"""
    type: NotRequired["capo_transcribe_streaming.types.string.String"]
    """<p>The type of PII identified. For example, <code>NAME</code> or <code>CREDIT_DEBIT_NUMBER</code>.</p>"""
    content: NotRequired["capo_transcribe_streaming.types.string.String"]
    """<p>The word or words identified as PII.</p>"""
    confidence: NotRequired["capo_transcribe_streaming.types.confidence.Confidence"]
    """<p>The confidence score associated with the identified PII entity in your audio.</p> <p>Confidence scores are values between 0 and 1. A larger value indicates a higher probability that the identified entity correctly matches the entity spoken in your media.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Entity:
    out: Entity = {}  # type: ignore[typeddict-item]
    if data.get("StartTime") is not None:
        out["start_time"] = float(data["StartTime"])
    else:
        out["start_time"] = 0
    if data.get("EndTime") is not None:
        out["end_time"] = float(data["EndTime"])
    else:
        out["end_time"] = 0
    if data.get("Category") is not None:
        out["category"] = data["Category"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    return out
