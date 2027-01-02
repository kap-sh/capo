"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#Alternative``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.entity_list
    import capo_transcribe_streaming.types.item_list
    import capo_transcribe_streaming.types.string


class Alternative(TypedDict, closed=True):
    transcript: NotRequired["capo_transcribe_streaming.types.string.String"]
    """<p>Contains transcribed text.</p>"""
    items: NotRequired["capo_transcribe_streaming.types.item_list.ItemList"]
    """<p>Contains words, phrases, or punctuation marks in your transcription output.</p>"""
    entities: NotRequired["capo_transcribe_streaming.types.entity_list.EntityList"]
    """<p>Contains entities identified as personally identifiable information (PII) in your transcription output.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Alternative:
    out: Alternative = {}  # type: ignore[typeddict-item]
    if data.get("Transcript") is not None:
        out["transcript"] = data["Transcript"]
    if data.get("Items") is not None:
        import capo_transcribe_streaming.types.item_list

        out["items"] = capo_transcribe_streaming.types.item_list._deserialize_json(
            data["Items"]
        )
    if data.get("Entities") is not None:
        import capo_transcribe_streaming.types.entity_list

        out["entities"] = capo_transcribe_streaming.types.entity_list._deserialize_json(
            data["Entities"]
        )
    return out
