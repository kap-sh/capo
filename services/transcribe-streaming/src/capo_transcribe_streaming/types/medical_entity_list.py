"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.medical_entity

MedicalEntityList: TypeAlias = list[
    "capo_transcribe_streaming.types.medical_entity.MedicalEntity"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MedicalEntityList:
    import capo_transcribe_streaming.types.medical_entity

    out: MedicalEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe_streaming.types.medical_entity._deserialize_json(item)
        )
    return out
