"""Generated from Smithy shape ``com.amazonaws.medialive#Ac4DrcProfile``."""

from typing import Literal, TypeAlias, cast

"""Ac4 Drc Profile"""
Ac4DrcProfile: TypeAlias = Literal[
    "AUTO",
    "FILM_LIGHT",
    "FILM_STANDARD",
    "MUSIC_LIGHT",
    "MUSIC_STANDARD",
    "NONE",
    "SPEECH",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Ac4DrcProfile) -> str:
    return value


def _deserialize_json(data: str) -> Ac4DrcProfile:
    return cast(Ac4DrcProfile, data)
