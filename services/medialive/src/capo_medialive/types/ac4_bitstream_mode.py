"""Generated from Smithy shape ``com.amazonaws.medialive#Ac4BitstreamMode``."""

from typing import Literal, TypeAlias, cast

"""Ac4 Bitstream Mode"""
Ac4BitstreamMode: TypeAlias = Literal[
    "COMPLETE_MAIN",
    "EMERGENCY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Ac4BitstreamMode) -> str:
    return value


def _deserialize_json(data: str) -> Ac4BitstreamMode:
    return cast(Ac4BitstreamMode, data)
