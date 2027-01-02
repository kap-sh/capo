"""Generated from Smithy shape ``com.amazonaws.devopsagent#TaskTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.task_type

TaskTypeList: TypeAlias = list["capo_devops_agent.types.task_type.TaskType"]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskTypeList) -> list:
    import capo_devops_agent.types.task_type

    out: list = []
    for item in value:
        out.append(capo_devops_agent.types.task_type._serialize_json(item))
    return out
