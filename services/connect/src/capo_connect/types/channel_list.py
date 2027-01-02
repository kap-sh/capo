"""Generated from Smithy shape ``com.amazonaws.connect#ChannelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.channel

ChannelList: TypeAlias = list["capo_connect.types.channel.Channel"]


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelList) -> list:
    import capo_connect.types.channel

    out: list = []
    for item in value:
        out.append(capo_connect.types.channel._serialize_json(item))
    return out
