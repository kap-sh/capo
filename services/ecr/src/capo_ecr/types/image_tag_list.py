"""Generated from Smithy shape ``com.amazonaws.ecr#ImageTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.image_tag

ImageTagList: TypeAlias = list["capo_ecr.types.image_tag.ImageTag"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImageTagList:
    return [item for item in data if item is not None]
