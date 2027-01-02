"""Generated from Smithy shape ``com.amazonaws.repostspace#ChannelRoleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_repostspace.types.channel_role

ChannelRoleList: TypeAlias = list["capo_repostspace.types.channel_role.ChannelRole"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChannelRoleList:
    import capo_repostspace.types.channel_role

    out: ChannelRoleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_repostspace.types.channel_role._deserialize_json(item))
    return out
