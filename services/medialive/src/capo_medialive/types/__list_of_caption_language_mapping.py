"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfCaptionLanguageMapping``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.caption_language_mapping

__listOfCaptionLanguageMapping: TypeAlias = list[
    "capo_medialive.types.caption_language_mapping.CaptionLanguageMapping"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfCaptionLanguageMapping) -> list:
    import capo_medialive.types.caption_language_mapping

    out: list = []
    for item in value:
        out.append(capo_medialive.types.caption_language_mapping._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfCaptionLanguageMapping:
    import capo_medialive.types.caption_language_mapping

    out: __listOfCaptionLanguageMapping = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.caption_language_mapping._deserialize_json(item)
        )
    return out
