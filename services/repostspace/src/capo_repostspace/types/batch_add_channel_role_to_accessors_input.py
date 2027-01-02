"""Generated from Smithy shape ``com.amazonaws.repostspace#BatchAddChannelRoleToAccessorsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_repostspace.types.accessor_id_list
    import capo_repostspace.types.channel_id
    import capo_repostspace.types.channel_role
    import capo_repostspace.types.space_id


class BatchAddChannelRoleToAccessorsInput(TypedDict, closed=True):
    space_id: "capo_repostspace.types.space_id.SpaceId"
    """<p>The unique ID of the private re:Post.</p>"""
    channel_id: "capo_repostspace.types.channel_id.ChannelId"
    """<p>The unique ID of the private re:Post channel.</p>"""
    accessor_ids: "capo_repostspace.types.accessor_id_list.AccessorIdList"
    """<p>The user or group identifiers to add the role to.</p>"""
    channel_role: "capo_repostspace.types.channel_role.ChannelRole"
    """<p>The channel role to add to the users or groups.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchAddChannelRoleToAccessorsInput) -> dict:
    out: dict = {}
    import capo_repostspace.types.accessor_id_list

    out["accessorIds"] = capo_repostspace.types.accessor_id_list._serialize_json(
        value["accessor_ids"]
    )
    import capo_repostspace.types.channel_role

    out["channelRole"] = capo_repostspace.types.channel_role._serialize_json(
        value["channel_role"]
    )
    return out
