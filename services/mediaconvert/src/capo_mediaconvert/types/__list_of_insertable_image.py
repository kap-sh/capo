"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfInsertableImage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.insertable_image

__listOfInsertableImage: TypeAlias = list[
    "capo_mediaconvert.types.insertable_image.InsertableImage"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfInsertableImage) -> list:
    import capo_mediaconvert.types.insertable_image

    out: list = []
    for item in value:
        out.append(capo_mediaconvert.types.insertable_image._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfInsertableImage:
    import capo_mediaconvert.types.insertable_image

    out: __listOfInsertableImage = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.insertable_image._deserialize_json(item))
    return out
