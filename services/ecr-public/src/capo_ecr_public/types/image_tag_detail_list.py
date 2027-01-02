"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ImageTagDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.image_tag_detail

ImageTagDetailList: TypeAlias = list[
    "capo_ecr_public.types.image_tag_detail.ImageTagDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImageTagDetailList:
    import capo_ecr_public.types.image_tag_detail

    out: ImageTagDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.image_tag_detail._deserialize_aws_json_1_1(item)
        )
    return out
