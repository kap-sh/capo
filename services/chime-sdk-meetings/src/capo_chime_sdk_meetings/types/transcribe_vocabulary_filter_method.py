"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#TranscribeVocabularyFilterMethod``."""

from typing import Literal, TypeAlias

TranscribeVocabularyFilterMethod: TypeAlias = Literal[
    "remove",
    "mask",
    "tag",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TranscribeVocabularyFilterMethod) -> str:
    return value
