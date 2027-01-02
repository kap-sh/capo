"""Generated from Smithy shape ``com.amazonaws.lightsail#ContainerImageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.container_image

ContainerImageList: TypeAlias = list[
    "capo_lightsail.types.container_image.ContainerImage"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContainerImageList:
    import capo_lightsail.types.container_image

    out: ContainerImageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.container_image._deserialize_aws_json_1_1(item))
    return out
