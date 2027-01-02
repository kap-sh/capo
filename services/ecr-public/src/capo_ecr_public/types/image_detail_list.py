"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ImageDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.image_detail

ImageDetailList: TypeAlias = list["capo_ecr_public.types.image_detail.ImageDetail"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImageDetailList:
    import capo_ecr_public.types.image_detail

    out: ImageDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr_public.types.image_detail._deserialize_aws_json_1_1(item))
    return out
