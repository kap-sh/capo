"""Generated from Smithy shape ``com.amazonaws.ecrpublic#EntitledImageDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.entitled_image_detail

EntitledImageDetailList: TypeAlias = list[
    "capo_ecr_public.types.entitled_image_detail.EntitledImageDetail"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: EntitledImageDetailList) -> list:
    import capo_ecr_public.types.entitled_image_detail

    out: list = []
    for item in value:
        out.append(
            capo_ecr_public.types.entitled_image_detail.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> EntitledImageDetailList:
    import capo_ecr_public.types.entitled_image_detail

    out: EntitledImageDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.entitled_image_detail.deserialize_aws_json_1_1(item)
        )
    return out
