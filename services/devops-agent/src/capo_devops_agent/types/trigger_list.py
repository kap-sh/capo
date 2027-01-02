"""Generated from Smithy shape ``com.amazonaws.devopsagent#TriggerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.trigger

TriggerList: TypeAlias = list["capo_devops_agent.types.trigger.Trigger"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TriggerList:
    import capo_devops_agent.types.trigger

    out: TriggerList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.trigger._deserialize_json(item))
    return out
