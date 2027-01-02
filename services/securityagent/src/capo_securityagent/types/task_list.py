"""Generated from Smithy shape ``com.amazonaws.securityagent#TaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.task

TaskList: TypeAlias = list["capo_securityagent.types.task.Task"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TaskList:
    import capo_securityagent.types.task

    out: TaskList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.task._deserialize_json(item))
    return out
