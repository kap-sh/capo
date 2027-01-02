"""Generated from Smithy shape ``com.amazonaws.ecs#ContainerImages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.container_image

ContainerImages: TypeAlias = list["capo_ecs.types.container_image.ContainerImage"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContainerImages:
    import capo_ecs.types.container_image

    out: ContainerImages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.container_image._deserialize_aws_json_1_1(item))
    return out
