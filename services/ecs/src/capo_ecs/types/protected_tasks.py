"""Generated from Smithy shape ``com.amazonaws.ecs#ProtectedTasks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.protected_task

ProtectedTasks: TypeAlias = list["capo_ecs.types.protected_task.ProtectedTask"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProtectedTasks:
    import capo_ecs.types.protected_task

    out: ProtectedTasks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.protected_task._deserialize_aws_json_1_1(item))
    return out
