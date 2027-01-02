"""Generated from Smithy shape ``com.amazonaws.batch#ListEcsTaskProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.ecs_task_properties

ListEcsTaskProperties: TypeAlias = list[
    "capo_batch.types.ecs_task_properties.EcsTaskProperties"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListEcsTaskProperties) -> list:
    import capo_batch.types.ecs_task_properties

    out: list = []
    for item in value:
        out.append(capo_batch.types.ecs_task_properties._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ListEcsTaskProperties:
    import capo_batch.types.ecs_task_properties

    out: ListEcsTaskProperties = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.ecs_task_properties._deserialize_json(item))
    return out
