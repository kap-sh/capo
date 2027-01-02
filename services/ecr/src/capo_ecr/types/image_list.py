"""Generated from Smithy shape ``com.amazonaws.ecr#ImageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.image

ImageList: TypeAlias = list["capo_ecr.types.image.Image"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImageList:
    import capo_ecr.types.image

    out: ImageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr.types.image._deserialize_aws_json_1_1(item))
    return out
