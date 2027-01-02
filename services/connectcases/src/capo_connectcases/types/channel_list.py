"""Generated from Smithy shape ``com.amazonaws.connectcases#ChannelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.channel

ChannelList: TypeAlias = list["capo_connectcases.types.channel.Channel"]


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelList) -> list:
    return list(value)
