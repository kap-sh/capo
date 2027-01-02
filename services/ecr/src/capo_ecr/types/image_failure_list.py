"""Generated from Smithy shape ``com.amazonaws.ecr#ImageFailureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.image_failure

ImageFailureList: TypeAlias = list["capo_ecr.types.image_failure.ImageFailure"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImageFailureList:
    import capo_ecr.types.image_failure

    out: ImageFailureList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr.types.image_failure._deserialize_aws_json_1_1(item))
    return out
