"""Generated from Smithy shape ``com.amazonaws.quicksight#GroupMemberList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.group_member

GroupMemberList: TypeAlias = list["capo_quicksight.types.group_member.GroupMember"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupMemberList:
    import capo_quicksight.types.group_member

    out: GroupMemberList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.group_member._deserialize_json(item))
    return out
