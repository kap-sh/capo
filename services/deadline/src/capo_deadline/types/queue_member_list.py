"""Generated from Smithy shape ``com.amazonaws.deadline#QueueMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.queue_member

QueueMemberList: TypeAlias = list["capo_deadline.types.queue_member.QueueMember"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueueMemberList:
    import capo_deadline.types.queue_member

    out: QueueMemberList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.queue_member._deserialize_json(item))
    return out
