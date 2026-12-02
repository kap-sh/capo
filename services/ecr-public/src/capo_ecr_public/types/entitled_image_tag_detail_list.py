"""Generated from Smithy shape ``com.amazonaws.ecrpublic#EntitledImageTagDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.entitled_image_tag_detail

EntitledImageTagDetailList: TypeAlias = list[
    "capo_ecr_public.types.entitled_image_tag_detail.EntitledImageTagDetail"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EntitledImageTagDetailList) -> list:
    import capo_ecr_public.types.entitled_image_tag_detail

    out: list = []
    for item in value:
        out.append(
            capo_ecr_public.types.entitled_image_tag_detail.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> EntitledImageTagDetailList:
    import capo_ecr_public.types.entitled_image_tag_detail

    out: EntitledImageTagDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.entitled_image_tag_detail.deserialize_aws_json_1_1(
                item
            )
        )
    return out
