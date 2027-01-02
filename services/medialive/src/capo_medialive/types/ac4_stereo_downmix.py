"""Generated from Smithy shape ``com.amazonaws.medialive#Ac4StereoDownmix``."""

from typing import Literal, TypeAlias, cast

"""Ac4 Stereo Downmix"""
Ac4StereoDownmix: TypeAlias = Literal[
    "AUTO",
    "LO_RO",
    "LT_RT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Ac4StereoDownmix) -> str:
    return value


def _deserialize_json(data: str) -> Ac4StereoDownmix:
    return cast(Ac4StereoDownmix, data)
