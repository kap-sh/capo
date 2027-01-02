"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfInputClipping``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.input_clipping

__listOfInputClipping: TypeAlias = list[
    "capo_mediaconvert.types.input_clipping.InputClipping"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfInputClipping) -> list:
    import capo_mediaconvert.types.input_clipping

    out: list = []
    for item in value:
        out.append(capo_mediaconvert.types.input_clipping._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfInputClipping:
    import capo_mediaconvert.types.input_clipping

    out: __listOfInputClipping = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.input_clipping._deserialize_json(item))
    return out
