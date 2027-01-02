"""Generated from Smithy shape ``com.amazonaws.devopsagent#UserMessage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.user_message_block

UserMessage: TypeAlias = list[
    "capo_devops_agent.types.user_message_block.UserMessageBlock"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserMessage:
    import capo_devops_agent.types.user_message_block

    out: UserMessage = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.user_message_block._deserialize_json(item))
    return out
