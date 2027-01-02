"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.medical_result

MedicalResultList: TypeAlias = list[
    "capo_transcribe_streaming.types.medical_result.MedicalResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MedicalResultList:
    import capo_transcribe_streaming.types.medical_result

    out: MedicalResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe_streaming.types.medical_result._deserialize_json(item)
        )
    return out
