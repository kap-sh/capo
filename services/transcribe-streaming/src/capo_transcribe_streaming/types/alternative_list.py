"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#AlternativeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.alternative

AlternativeList: TypeAlias = list[
    "capo_transcribe_streaming.types.alternative.Alternative"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> AlternativeList:
    import capo_transcribe_streaming.types.alternative

    out: AlternativeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe_streaming.types.alternative.deserialize_json(item))
    return out
