"""Generated from Smithy shape ``com.amazonaws.devopsagent#ExecutionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.execution

ExecutionList: TypeAlias = list["capo_devops_agent.types.execution.Execution"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExecutionList:
    import capo_devops_agent.types.execution

    out: ExecutionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.execution._deserialize_json(item))
    return out
