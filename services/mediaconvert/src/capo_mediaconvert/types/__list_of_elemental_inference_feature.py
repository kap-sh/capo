"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfElementalInferenceFeature``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.elemental_inference_feature

__listOfElementalInferenceFeature: TypeAlias = list[
    "capo_mediaconvert.types.elemental_inference_feature.ElementalInferenceFeature"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfElementalInferenceFeature:
    import capo_mediaconvert.types.elemental_inference_feature

    out: __listOfElementalInferenceFeature = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconvert.types.elemental_inference_feature._deserialize_json(item)
        )
    return out
