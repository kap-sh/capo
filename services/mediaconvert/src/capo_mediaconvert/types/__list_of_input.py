"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfInput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.input

__listOfInput: TypeAlias = list["capo_mediaconvert.types.input.Input"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfInput) -> list:
    import capo_mediaconvert.types.input

    out: list = []
    for item in value:
        out.append(capo_mediaconvert.types.input._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfInput:
    import capo_mediaconvert.types.input

    out: __listOfInput = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.input._deserialize_json(item))
    return out
