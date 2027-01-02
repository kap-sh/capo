"""Generated from Smithy shape ``com.amazonaws.connect#TranscriptionLanguageCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.transcription_language_code

TranscriptionLanguageCodeList: TypeAlias = list[
    "capo_connect.types.transcription_language_code.TranscriptionLanguageCode"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TranscriptionLanguageCodeList) -> list:
    return list(value)


def _deserialize_json(data: list) -> TranscriptionLanguageCodeList:
    return [item for item in data if item is not None]
