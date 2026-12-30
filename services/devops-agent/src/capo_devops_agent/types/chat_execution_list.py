"""Generated from Smithy shape ``com.amazonaws.devopsagent#ChatExecutionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.chat_execution

ChatExecutionList: TypeAlias = list[
    "capo_devops_agent.types.chat_execution.ChatExecution"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ChatExecutionList:
    import capo_devops_agent.types.chat_execution

    out: ChatExecutionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.chat_execution.deserialize_json(item))
    return out
