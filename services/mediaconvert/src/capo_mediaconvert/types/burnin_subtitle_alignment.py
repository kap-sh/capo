"""Generated from Smithy shape ``com.amazonaws.mediaconvert#BurninSubtitleAlignment``."""

from typing import Literal, TypeAlias, cast

"""Specify the alignment of your captions. If no explicit x_position is provided, setting alignment to centered will placethe captions at the bottom center of the output. Similarly, setting a left alignment willalign captions to the bottom left of the output. If x and y positions are given in conjunction with the alignment parameter, the font will be justified (either left or centered) relative to those coordinates."""
BurninSubtitleAlignment: TypeAlias = Literal[
    "CENTERED",
    "LEFT",
    "AUTO",
]


# --- restJson1 ser/de ---
def _serialize_json(value: BurninSubtitleAlignment) -> str:
    return value


def _deserialize_json(data: str) -> BurninSubtitleAlignment:
    return cast(BurninSubtitleAlignment, data)
