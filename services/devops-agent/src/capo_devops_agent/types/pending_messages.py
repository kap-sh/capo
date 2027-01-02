"""Generated from Smithy shape ``com.amazonaws.devopsagent#PendingMessages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.pending_message

PendingMessages: TypeAlias = list[
    "capo_devops_agent.types.pending_message.PendingMessage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PendingMessages:
    import capo_devops_agent.types.pending_message

    out: PendingMessages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.pending_message._deserialize_json(item))
    return out
