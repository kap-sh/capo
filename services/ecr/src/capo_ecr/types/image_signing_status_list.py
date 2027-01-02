"""Generated from Smithy shape ``com.amazonaws.ecr#ImageSigningStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.image_signing_status

ImageSigningStatusList: TypeAlias = list[
    "capo_ecr.types.image_signing_status.ImageSigningStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImageSigningStatusList:
    import capo_ecr.types.image_signing_status

    out: ImageSigningStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr.types.image_signing_status._deserialize_aws_json_1_1(item))
    return out
