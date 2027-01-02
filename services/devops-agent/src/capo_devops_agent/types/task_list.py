"""Generated from Smithy shape ``com.amazonaws.devopsagent#TaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.task

TaskList: TypeAlias = list["capo_devops_agent.types.task.Task"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TaskList:
    import capo_devops_agent.types.task

    out: TaskList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.task._deserialize_json(item))
    return out
