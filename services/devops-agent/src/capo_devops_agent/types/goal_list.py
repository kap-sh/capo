"""Generated from Smithy shape ``com.amazonaws.devopsagent#GoalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.goal

GoalList: TypeAlias = list["capo_devops_agent.types.goal.Goal"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GoalList:
    import capo_devops_agent.types.goal

    out: GoalList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.goal._deserialize_json(item))
    return out
