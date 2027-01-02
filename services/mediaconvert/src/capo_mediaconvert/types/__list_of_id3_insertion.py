"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfId3Insertion``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.id3_insertion

__listOfId3Insertion: TypeAlias = list[
    "capo_mediaconvert.types.id3_insertion.Id3Insertion"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfId3Insertion) -> list:
    import capo_mediaconvert.types.id3_insertion

    out: list = []
    for item in value:
        out.append(capo_mediaconvert.types.id3_insertion._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfId3Insertion:
    import capo_mediaconvert.types.id3_insertion

    out: __listOfId3Insertion = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.id3_insertion._deserialize_json(item))
    return out
