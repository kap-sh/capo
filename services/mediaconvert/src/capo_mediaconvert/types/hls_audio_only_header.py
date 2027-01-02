"""Generated from Smithy shape ``com.amazonaws.mediaconvert#HlsAudioOnlyHeader``."""

from typing import Literal, TypeAlias, cast

"""Ignore this setting unless you are using FairPlay DRM with Verimatrix and you encounter playback issues. Keep the default value, Include, to output audio-only headers. Choose Exclude to remove the audio-only headers from your audio segments."""
HlsAudioOnlyHeader: TypeAlias = Literal[
    "INCLUDE",
    "EXCLUDE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: HlsAudioOnlyHeader) -> str:
    return value


def _deserialize_json(data: str) -> HlsAudioOnlyHeader:
    return cast(HlsAudioOnlyHeader, data)
