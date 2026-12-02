"""Generated from Smithy shape ``com.amazonaws.backupexternal#SizingNasDataProfile``."""

from typing import Literal, TypeAlias, cast

SizingNasDataProfile: TypeAlias = Literal[
    "STANDARD",
    "STRUCTURED",
    "NON_DEDUPABLE",
]


# --- restJson1 ser/de ---
def serialize_json(value: SizingNasDataProfile) -> str:
    return value


def deserialize_json(data: str) -> SizingNasDataProfile:
    return cast(SizingNasDataProfile, data)
