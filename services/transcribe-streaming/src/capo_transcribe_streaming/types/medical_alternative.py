"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalAlternative``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.medical_entity_list
    import capo_transcribe_streaming.types.medical_item_list
    import capo_transcribe_streaming.types.string


class MedicalAlternative(TypedDict, closed=True):
    transcript: NotRequired["capo_transcribe_streaming.types.string.String"]
    """<p>Contains transcribed text.</p>"""
    items: NotRequired[
        "capo_transcribe_streaming.types.medical_item_list.MedicalItemList"
    ]
    """<p>Contains words, phrases, or punctuation marks in your transcription output.</p>"""
    entities: NotRequired[
        "capo_transcribe_streaming.types.medical_entity_list.MedicalEntityList"
    ]
    """<p>Contains entities identified as personal health information (PHI) in your transcription output.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MedicalAlternative:
    out: MedicalAlternative = {}  # type: ignore[typeddict-item]
    if data.get("Transcript") is not None:
        out["transcript"] = data["Transcript"]
    if data.get("Items") is not None:
        import capo_transcribe_streaming.types.medical_item_list

        out["items"] = (
            capo_transcribe_streaming.types.medical_item_list._deserialize_json(
                data["Items"]
            )
        )
    if data.get("Entities") is not None:
        import capo_transcribe_streaming.types.medical_entity_list

        out["entities"] = (
            capo_transcribe_streaming.types.medical_entity_list._deserialize_json(
                data["Entities"]
            )
        )
    return out
