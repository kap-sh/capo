"""Generated from Smithy shape ``com.amazonaws.medialive#Ac4CenterMixLevel``."""

from typing import Literal, TypeAlias, cast

"""Ac4 Center Mix Level"""
Ac4CenterMixLevel: TypeAlias = Literal[
    "AUTO",
    "LEVEL_0_0",
    "LEVEL_MINUS_1_5",
    "LEVEL_MINUS_3_0",
    "LEVEL_MINUS_4_5",
    "LEVEL_MINUS_6_0",
    "LEVEL_PLUS_1_5",
    "LEVEL_PLUS_3_0",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Ac4CenterMixLevel) -> str:
    return value


def _deserialize_json(data: str) -> Ac4CenterMixLevel:
    return cast(Ac4CenterMixLevel, data)
