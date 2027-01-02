"""Generated from Smithy shape ``com.amazonaws.devopsagent#TaskStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.task_status

TaskStatusList: TypeAlias = list["capo_devops_agent.types.task_status.TaskStatus"]


# --- restJson1 ser/de ---
def _serialize_json(value: TaskStatusList) -> list:
    import capo_devops_agent.types.task_status

    out: list = []
    for item in value:
        out.append(capo_devops_agent.types.task_status._serialize_json(item))
    return out
