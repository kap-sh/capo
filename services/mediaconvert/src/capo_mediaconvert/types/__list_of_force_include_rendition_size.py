"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfForceIncludeRenditionSize``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.force_include_rendition_size

__listOfForceIncludeRenditionSize: TypeAlias = list[
    "capo_mediaconvert.types.force_include_rendition_size.ForceIncludeRenditionSize"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfForceIncludeRenditionSize) -> list:
    import capo_mediaconvert.types.force_include_rendition_size

    out: list = []
    for item in value:
        out.append(
            capo_mediaconvert.types.force_include_rendition_size._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> __listOfForceIncludeRenditionSize:
    import capo_mediaconvert.types.force_include_rendition_size

    out: __listOfForceIncludeRenditionSize = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconvert.types.force_include_rendition_size._deserialize_json(item)
        )
    return out
