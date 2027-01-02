"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfCaptionSelector``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.caption_selector

__listOfCaptionSelector: TypeAlias = list[
    "capo_medialive.types.caption_selector.CaptionSelector"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfCaptionSelector) -> list:
    import capo_medialive.types.caption_selector

    out: list = []
    for item in value:
        out.append(capo_medialive.types.caption_selector._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfCaptionSelector:
    import capo_medialive.types.caption_selector

    out: __listOfCaptionSelector = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.caption_selector._deserialize_json(item))
    return out
