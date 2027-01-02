"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonContainerImages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.daemon_container_image

DaemonContainerImages: TypeAlias = list[
    "capo_ecs.types.daemon_container_image.DaemonContainerImage"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DaemonContainerImages:
    import capo_ecs.types.daemon_container_image

    out: DaemonContainerImages = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecs.types.daemon_container_image._deserialize_aws_json_1_1(item)
        )
    return out
