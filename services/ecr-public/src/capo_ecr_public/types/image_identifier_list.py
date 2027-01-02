"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ImageIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.image_identifier

ImageIdentifierList: TypeAlias = list[
    "capo_ecr_public.types.image_identifier.ImageIdentifier"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImageIdentifierList) -> list:
    import capo_ecr_public.types.image_identifier

    out: list = []
    for item in value:
        out.append(capo_ecr_public.types.image_identifier._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ImageIdentifierList:
    import capo_ecr_public.types.image_identifier

    out: ImageIdentifierList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.image_identifier._deserialize_aws_json_1_1(item)
        )
    return out
