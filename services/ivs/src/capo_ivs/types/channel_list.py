"""Generated from Smithy shape ``com.amazonaws.ivs#ChannelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.channel_summary

ChannelList: TypeAlias = list["capo_ivs.types.channel_summary.ChannelSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ChannelList:
    import capo_ivs.types.channel_summary

    out: ChannelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs.types.channel_summary.deserialize_json(item))
    return out
