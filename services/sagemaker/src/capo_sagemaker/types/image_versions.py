"""Generated from Smithy shape ``com.amazonaws.sagemaker#ImageVersions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.image_version

ImageVersions: TypeAlias = list["capo_sagemaker.types.image_version.ImageVersion"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImageVersions:
    import capo_sagemaker.types.image_version

    out: ImageVersions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.image_version._deserialize_aws_json_1_1(item))
    return out
