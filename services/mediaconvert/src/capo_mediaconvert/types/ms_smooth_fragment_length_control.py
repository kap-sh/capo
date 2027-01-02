"""Generated from Smithy shape ``com.amazonaws.mediaconvert#MsSmoothFragmentLengthControl``."""

from typing import Literal, TypeAlias, cast

"""Specify how you want MediaConvert to determine the fragment length. Choose Exact to have the encoder use the exact length that you specify with the setting Fragment length. This might result in extra I-frames. Choose Multiple of GOP to have the encoder round up the segment lengths to match the next GOP boundary."""
MsSmoothFragmentLengthControl: TypeAlias = Literal[
    "EXACT",
    "GOP_MULTIPLE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MsSmoothFragmentLengthControl) -> str:
    return value


def _deserialize_json(data: str) -> MsSmoothFragmentLengthControl:
    return cast(MsSmoothFragmentLengthControl, data)
