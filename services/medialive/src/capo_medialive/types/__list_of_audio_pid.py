"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfAudioPid``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.audio_pid

__listOfAudioPid: TypeAlias = list["capo_medialive.types.audio_pid.AudioPid"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfAudioPid) -> list:
    import capo_medialive.types.audio_pid

    out: list = []
    for item in value:
        out.append(capo_medialive.types.audio_pid._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfAudioPid:
    import capo_medialive.types.audio_pid

    out: __listOfAudioPid = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.audio_pid._deserialize_json(item))
    return out
