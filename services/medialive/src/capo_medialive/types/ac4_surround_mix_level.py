"""Generated from Smithy shape ``com.amazonaws.medialive#Ac4SurroundMixLevel``."""

from typing import Literal, TypeAlias, cast

"""Ac4 Surround Mix Level"""
Ac4SurroundMixLevel: TypeAlias = Literal[
    "AUTO",
    "LEVEL_0_0",
    "LEVEL_MINUS_1_5",
    "LEVEL_MINUS_3_0",
    "LEVEL_MINUS_4_5",
    "LEVEL_MINUS_6_0",
    "LEVEL_MINUS_INF",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Ac4SurroundMixLevel) -> str:
    return value


def _deserialize_json(data: str) -> Ac4SurroundMixLevel:
    return cast(Ac4SurroundMixLevel, data)
