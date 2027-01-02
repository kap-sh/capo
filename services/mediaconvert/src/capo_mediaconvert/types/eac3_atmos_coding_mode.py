"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Eac3AtmosCodingMode``."""

from typing import Literal, TypeAlias, cast

"""The coding mode for Dolby Digital Plus JOC (Atmos)."""
Eac3AtmosCodingMode: TypeAlias = Literal[
    "CODING_MODE_AUTO",
    "CODING_MODE_5_1_4",
    "CODING_MODE_7_1_4",
    "CODING_MODE_9_1_6",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Eac3AtmosCodingMode) -> str:
    return value


def _deserialize_json(data: str) -> Eac3AtmosCodingMode:
    return cast(Eac3AtmosCodingMode, data)
