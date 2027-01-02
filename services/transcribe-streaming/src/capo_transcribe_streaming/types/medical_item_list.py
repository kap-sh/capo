"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalItemList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.medical_item

MedicalItemList: TypeAlias = list[
    "capo_transcribe_streaming.types.medical_item.MedicalItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MedicalItemList:
    import capo_transcribe_streaming.types.medical_item

    out: MedicalItemList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe_streaming.types.medical_item._deserialize_json(item))
    return out
