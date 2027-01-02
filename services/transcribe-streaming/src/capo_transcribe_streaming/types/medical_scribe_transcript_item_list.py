"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalScribeTranscriptItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.medical_scribe_transcript_item

MedicalScribeTranscriptItemList: TypeAlias = list[
    "capo_transcribe_streaming.types.medical_scribe_transcript_item.MedicalScribeTranscriptItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MedicalScribeTranscriptItemList:
    import capo_transcribe_streaming.types.medical_scribe_transcript_item

    out: MedicalScribeTranscriptItemList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe_streaming.types.medical_scribe_transcript_item._deserialize_json(
                item
            )
        )
    return out
