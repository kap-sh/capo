"""Generated from Smithy shape ``com.amazonaws.sagemaker#Images``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.image

Images: TypeAlias = list["capo_sagemaker.types.image.Image"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Images:
    import capo_sagemaker.types.image

    out: Images = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.image._deserialize_aws_json_1_1(item))
    return out
