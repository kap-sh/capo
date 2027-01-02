"""Generated from Smithy shape ``com.amazonaws.medialive#Ac4HeightDownmixGain``."""

from typing import Literal, TypeAlias, cast

"""Ac4 Height Downmix Gain"""
Ac4HeightDownmixGain: TypeAlias = Literal[
    "AUTO",
    "GAIN_0_0",
    "GAIN_MINUS_12_0",
    "GAIN_MINUS_1_5",
    "GAIN_MINUS_3_0",
    "GAIN_MINUS_4_5",
    "GAIN_MINUS_6_0",
    "GAIN_MINUS_9_0",
    "GAIN_MINUS_INF",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Ac4HeightDownmixGain) -> str:
    return value


def _deserialize_json(data: str) -> Ac4HeightDownmixGain:
    return cast(Ac4HeightDownmixGain, data)
