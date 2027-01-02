"""Generated from Smithy shape ``com.amazonaws.ecs#ContainerInstances``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.container_instance

ContainerInstances: TypeAlias = list[
    "capo_ecs.types.container_instance.ContainerInstance"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContainerInstances:
    import capo_ecs.types.container_instance

    out: ContainerInstances = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.container_instance._deserialize_aws_json_1_1(item))
    return out
