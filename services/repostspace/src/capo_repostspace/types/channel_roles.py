"""Generated from Smithy shape ``com.amazonaws.repostspace#ChannelRoles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_repostspace.types.accessor_id
    import capo_repostspace.types.channel_role_list

ChannelRoles: TypeAlias = dict[
    "capo_repostspace.types.accessor_id.AccessorId",
    "capo_repostspace.types.channel_role_list.ChannelRoleList",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChannelRoles:
    out: ChannelRoles = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_repostspace.types.channel_role_list

        out[key] = capo_repostspace.types.channel_role_list._deserialize_json(value)
    return out
