"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfCmafImageBasedTrickPlayVariant``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.cmaf_image_based_trick_play_variant

__listOfCmafImageBasedTrickPlayVariant: TypeAlias = list[
    "capo_mediaconvert.types.cmaf_image_based_trick_play_variant.CmafImageBasedTrickPlayVariant"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfCmafImageBasedTrickPlayVariant) -> list:
    import capo_mediaconvert.types.cmaf_image_based_trick_play_variant

    out: list = []
    for item in value:
        out.append(
            capo_mediaconvert.types.cmaf_image_based_trick_play_variant._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> __listOfCmafImageBasedTrickPlayVariant:
    import capo_mediaconvert.types.cmaf_image_based_trick_play_variant

    out: __listOfCmafImageBasedTrickPlayVariant = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconvert.types.cmaf_image_based_trick_play_variant._deserialize_json(
                item
            )
        )
    return out
