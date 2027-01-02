"""Generated from Smithy shape ``com.amazonaws.rekognition#CustomizationFeatures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.customization_feature

CustomizationFeatures: TypeAlias = list[
    "capo_rekognition.types.customization_feature.CustomizationFeature"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomizationFeatures) -> list:
    import capo_rekognition.types.customization_feature

    out: list = []
    for item in value:
        out.append(
            capo_rekognition.types.customization_feature._serialize_aws_json_1_1(item)
        )
    return out
