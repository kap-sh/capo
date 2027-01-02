"""Generated from Smithy shape ``com.amazonaws.ecrpublic#EntitledImageDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.entitled_image_detail

EntitledImageDetailList: TypeAlias = list[
    "capo_ecr_public.types.entitled_image_detail.EntitledImageDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EntitledImageDetailList:
    import capo_ecr_public.types.entitled_image_detail

    out: EntitledImageDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.entitled_image_detail._deserialize_aws_json_1_1(item)
        )
    return out
