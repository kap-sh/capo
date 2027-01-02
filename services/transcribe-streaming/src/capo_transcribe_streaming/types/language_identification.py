"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#LanguageIdentification``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.language_with_score

LanguageIdentification: TypeAlias = list[
    "capo_transcribe_streaming.types.language_with_score.LanguageWithScore"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LanguageIdentification:
    import capo_transcribe_streaming.types.language_with_score

    out: LanguageIdentification = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe_streaming.types.language_with_score._deserialize_json(item)
        )
    return out
