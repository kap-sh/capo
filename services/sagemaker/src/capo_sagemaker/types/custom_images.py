"""Generated from Smithy shape ``com.amazonaws.sagemaker#CustomImages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.custom_image

CustomImages: TypeAlias = list["capo_sagemaker.types.custom_image.CustomImage"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomImages) -> list:
    import capo_sagemaker.types.custom_image

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.custom_image._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> CustomImages:
    import capo_sagemaker.types.custom_image

    out: CustomImages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.custom_image._deserialize_aws_json_1_1(item))
    return out
