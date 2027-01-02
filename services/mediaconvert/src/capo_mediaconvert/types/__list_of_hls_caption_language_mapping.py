"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfHlsCaptionLanguageMapping``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.hls_caption_language_mapping

__listOfHlsCaptionLanguageMapping: TypeAlias = list[
    "capo_mediaconvert.types.hls_caption_language_mapping.HlsCaptionLanguageMapping"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfHlsCaptionLanguageMapping) -> list:
    import capo_mediaconvert.types.hls_caption_language_mapping

    out: list = []
    for item in value:
        out.append(
            capo_mediaconvert.types.hls_caption_language_mapping._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> __listOfHlsCaptionLanguageMapping:
    import capo_mediaconvert.types.hls_caption_language_mapping

    out: __listOfHlsCaptionLanguageMapping = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconvert.types.hls_caption_language_mapping._deserialize_json(item)
        )
    return out
