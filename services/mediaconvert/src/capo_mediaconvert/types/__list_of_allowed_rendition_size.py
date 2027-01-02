"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfAllowedRenditionSize``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.allowed_rendition_size

__listOfAllowedRenditionSize: TypeAlias = list[
    "capo_mediaconvert.types.allowed_rendition_size.AllowedRenditionSize"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfAllowedRenditionSize) -> list:
    import capo_mediaconvert.types.allowed_rendition_size

    out: list = []
    for item in value:
        out.append(capo_mediaconvert.types.allowed_rendition_size._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfAllowedRenditionSize:
    import capo_mediaconvert.types.allowed_rendition_size

    out: __listOfAllowedRenditionSize = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconvert.types.allowed_rendition_size._deserialize_json(item)
        )
    return out
