"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#SpeakerSearchResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.speaker_search_result

SpeakerSearchResultList: TypeAlias = list[
    "capo_chime_sdk_voice.types.speaker_search_result.SpeakerSearchResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SpeakerSearchResultList:
    import capo_chime_sdk_voice.types.speaker_search_result

    out: SpeakerSearchResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_voice.types.speaker_search_result._deserialize_json(item)
        )
    return out
