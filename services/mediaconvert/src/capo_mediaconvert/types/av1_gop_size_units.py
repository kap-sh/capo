"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Av1GopSizeUnits``."""

from typing import Literal, TypeAlias, cast

"""Specify the units for GOP size. If you don't specify a value, MediaConvert treats GOP size as a number of frames. With AV1, MediaConvert can't choose the GOP length for you, so there is no automatic option here: specify the GOP length in the related setting GOP size, in frames or in seconds."""
Av1GopSizeUnits: TypeAlias = Literal[
    "FRAMES",
    "SECONDS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Av1GopSizeUnits) -> str:
    return value


def _deserialize_json(data: str) -> Av1GopSizeUnits:
    return cast(Av1GopSizeUnits, data)
