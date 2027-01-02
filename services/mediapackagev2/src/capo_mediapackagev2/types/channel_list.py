"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#ChannelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.channel_list_configuration

ChannelList: TypeAlias = list[
    "capo_mediapackagev2.types.channel_list_configuration.ChannelListConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChannelList:
    import capo_mediapackagev2.types.channel_list_configuration

    out: ChannelList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediapackagev2.types.channel_list_configuration._deserialize_json(item)
        )
    return out
