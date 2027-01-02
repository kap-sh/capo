"""Generated from Smithy shape ``com.amazonaws.medialive#Ac4HeightDownmixTarget``."""

from typing import Literal, TypeAlias, cast

"""Ac4 Height Downmix Target"""
Ac4HeightDownmixTarget: TypeAlias = Literal[
    "AUTO",
    "FRONT",
    "FRONT_AND_SURROUND",
    "SURROUND",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Ac4HeightDownmixTarget) -> str:
    return value


def _deserialize_json(data: str) -> Ac4HeightDownmixTarget:
    return cast(Ac4HeightDownmixTarget, data)
