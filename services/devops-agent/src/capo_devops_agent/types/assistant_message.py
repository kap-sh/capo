"""Generated from Smithy shape ``com.amazonaws.devopsagent#AssistantMessage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.assistant_message_block

AssistantMessage: TypeAlias = list[
    "capo_devops_agent.types.assistant_message_block.AssistantMessageBlock"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssistantMessage:
    import capo_devops_agent.types.assistant_message_block

    out: AssistantMessage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_agent.types.assistant_message_block._deserialize_json(item)
        )
    return out
