"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfRectangle``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.rectangle

__listOfRectangle: TypeAlias = list["capo_mediaconvert.types.rectangle.Rectangle"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfRectangle) -> list:
    import capo_mediaconvert.types.rectangle

    out: list = []
    for item in value:
        out.append(capo_mediaconvert.types.rectangle._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfRectangle:
    import capo_mediaconvert.types.rectangle

    out: __listOfRectangle = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.rectangle._deserialize_json(item))
    return out
