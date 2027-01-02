"""Generated from Smithy shape ``com.amazonaws.medialive#Ac4CodingMode``."""

from typing import Literal, TypeAlias, cast

"""Ac4 Coding Mode"""
Ac4CodingMode: TypeAlias = Literal[
    "CODING_MODE_2_0",
    "CODING_MODE_5_1",
    "CODING_MODE_5_1_4",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Ac4CodingMode) -> str:
    return value


def _deserialize_json(data: str) -> Ac4CodingMode:
    return cast(Ac4CodingMode, data)
