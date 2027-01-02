"""Generated from Smithy shape ``com.amazonaws.ecs#Containers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.container

Containers: TypeAlias = list["capo_ecs.types.container.Container"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Containers:
    import capo_ecs.types.container

    out: Containers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.container._deserialize_aws_json_1_1(item))
    return out
