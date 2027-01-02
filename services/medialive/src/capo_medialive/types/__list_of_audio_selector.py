"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfAudioSelector``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.audio_selector

__listOfAudioSelector: TypeAlias = list[
    "capo_medialive.types.audio_selector.AudioSelector"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfAudioSelector) -> list:
    import capo_medialive.types.audio_selector

    out: list = []
    for item in value:
        out.append(capo_medialive.types.audio_selector._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfAudioSelector:
    import capo_medialive.types.audio_selector

    out: __listOfAudioSelector = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.audio_selector._deserialize_json(item))
    return out
