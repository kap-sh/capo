"""Generated from Smithy shape ``com.amazonaws.mediaconvert#AacCodecProfile``."""

from typing import Literal, TypeAlias, cast

"""Specify the AAC profile. For the widest player compatibility and where higher bitrates are acceptable: Keep the default profile, LC (AAC-LC) For improved audio performance at lower bitrates: Choose HEV1 or HEV2. HEV1 (AAC-HE v1) adds spectral band replication to improve speech audio at low bitrates. HEV2 (AAC-HE v2) adds parametric stereo, which optimizes for encoding stereo audio at very low bitrates. For improved audio quality at lower bitrates, adaptive audio bitrate switching, and loudness control: Choose XHE."""
AacCodecProfile: TypeAlias = Literal[
    "LC",
    "HEV1",
    "HEV2",
    "XHE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AacCodecProfile) -> str:
    return value


def _deserialize_json(data: str) -> AacCodecProfile:
    return cast(AacCodecProfile, data)
