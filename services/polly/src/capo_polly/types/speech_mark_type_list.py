"""Generated from Smithy shape ``com.amazonaws.polly#SpeechMarkTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_polly.types.speech_mark_type

SpeechMarkTypeList: TypeAlias = list["capo_polly.types.speech_mark_type.SpeechMarkType"]


# --- restJson1 ser/de ---
def _serialize_json(value: SpeechMarkTypeList) -> list:
    import capo_polly.types.speech_mark_type

    out: list = []
    for item in value:
        out.append(capo_polly.types.speech_mark_type._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SpeechMarkTypeList:
    import capo_polly.types.speech_mark_type

    out: SpeechMarkTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_polly.types.speech_mark_type._deserialize_json(item))
    return out
