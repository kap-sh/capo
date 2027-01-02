"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#Item``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.boolean
    import capo_transcribe_streaming.types.confidence
    import capo_transcribe_streaming.types.double
    import capo_transcribe_streaming.types.item_type
    import capo_transcribe_streaming.types.stable
    import capo_transcribe_streaming.types.string


class Item(TypedDict, closed=True):
    start_time: "capo_transcribe_streaming.types.double.Double"
    """<p>The start time of the transcribed item in seconds, with millisecond precision (e.g., 1.056)</p>"""
    end_time: "capo_transcribe_streaming.types.double.Double"
    """<p>The end time of the transcribed item in seconds, with millisecond precision (e.g., 1.056)</p>"""
    type: NotRequired["capo_transcribe_streaming.types.item_type.ItemType"]
    """<p>The type of item identified. Options are: <code>PRONUNCIATION</code> (spoken words) and <code>PUNCTUATION</code>.</p>"""
    content: NotRequired["capo_transcribe_streaming.types.string.String"]
    """<p>The word or punctuation that was transcribed.</p>"""
    vocabulary_filter_match: "capo_transcribe_streaming.types.boolean.Boolean"
    """<p>Indicates whether the specified item matches a word in the vocabulary filter included in your request. If <code>true</code>, there is a vocabulary filter match.</p>"""
    speaker: NotRequired["capo_transcribe_streaming.types.string.String"]
    """<p>If speaker partitioning is enabled, <code>Speaker</code> labels the speaker of the specified item.</p>"""
    confidence: NotRequired["capo_transcribe_streaming.types.confidence.Confidence"]
    """<p>The confidence score associated with a word or phrase in your transcript.</p> <p>Confidence scores are values between 0 and 1. A larger value indicates a higher probability that the identified item correctly matches the item spoken in your media.</p>"""
    stable: NotRequired["capo_transcribe_streaming.types.stable.Stable"]
    """<p>If partial result stabilization is enabled, <code>Stable</code> indicates whether the specified item is stable (<code>true</code>) or if it may change when the segment is complete (<code>false</code>).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Item:
    out: Item = {}  # type: ignore[typeddict-item]
    if data.get("StartTime") is not None:
        out["start_time"] = float(data["StartTime"])
    else:
        out["start_time"] = 0
    if data.get("EndTime") is not None:
        out["end_time"] = float(data["EndTime"])
    else:
        out["end_time"] = 0
    if data.get("Type") is not None:
        import capo_transcribe_streaming.types.item_type

        out["type"] = capo_transcribe_streaming.types.item_type._deserialize_json(
            data["Type"]
        )
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    if data.get("VocabularyFilterMatch") is not None:
        out["vocabulary_filter_match"] = data["VocabularyFilterMatch"]
    else:
        out["vocabulary_filter_match"] = False
    if data.get("Speaker") is not None:
        out["speaker"] = data["Speaker"]
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    if data.get("Stable") is not None:
        out["stable"] = data["Stable"]
    return out
