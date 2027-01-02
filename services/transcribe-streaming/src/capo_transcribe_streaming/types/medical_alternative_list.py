"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalAlternativeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.medical_alternative

MedicalAlternativeList: TypeAlias = list[
    "capo_transcribe_streaming.types.medical_alternative.MedicalAlternative"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MedicalAlternativeList:
    import capo_transcribe_streaming.types.medical_alternative

    out: MedicalAlternativeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe_streaming.types.medical_alternative._deserialize_json(item)
        )
    return out
