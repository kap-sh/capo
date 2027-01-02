"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfCaptionDescription``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.caption_description

__listOfCaptionDescription: TypeAlias = list[
    "capo_mediaconvert.types.caption_description.CaptionDescription"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfCaptionDescription) -> list:
    import capo_mediaconvert.types.caption_description

    out: list = []
    for item in value:
        out.append(capo_mediaconvert.types.caption_description._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfCaptionDescription:
    import capo_mediaconvert.types.caption_description

    out: __listOfCaptionDescription = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.caption_description._deserialize_json(item))
    return out
