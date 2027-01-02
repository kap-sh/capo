"""Generated from Smithy shape ``com.amazonaws.qbusiness#Conversations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.conversation

Conversations: TypeAlias = list["capo_qbusiness.types.conversation.Conversation"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Conversations:
    import capo_qbusiness.types.conversation

    out: Conversations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.conversation._deserialize_json(item))
    return out
