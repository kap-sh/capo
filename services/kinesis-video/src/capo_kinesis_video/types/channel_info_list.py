"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#ChannelInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_video.types.channel_info

ChannelInfoList: TypeAlias = list["capo_kinesis_video.types.channel_info.ChannelInfo"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ChannelInfoList:
    import capo_kinesis_video.types.channel_info

    out: ChannelInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kinesis_video.types.channel_info.deserialize_json(item))
    return out
