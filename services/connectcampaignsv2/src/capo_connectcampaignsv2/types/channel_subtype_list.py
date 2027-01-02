"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#ChannelSubtypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.channel_subtype

ChannelSubtypeList: TypeAlias = list[
    "capo_connectcampaignsv2.types.channel_subtype.ChannelSubtype"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChannelSubtypeList:
    return [item for item in data if item is not None]
