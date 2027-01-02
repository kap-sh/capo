"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfAudioTrack``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.audio_track

__listOfAudioTrack: TypeAlias = list["capo_medialive.types.audio_track.AudioTrack"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfAudioTrack) -> list:
    import capo_medialive.types.audio_track

    out: list = []
    for item in value:
        out.append(capo_medialive.types.audio_track._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfAudioTrack:
    import capo_medialive.types.audio_track

    out: __listOfAudioTrack = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.audio_track._deserialize_json(item))
    return out
