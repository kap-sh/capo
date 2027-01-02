"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#ChannelGroupsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.channel_group_list_configuration

ChannelGroupsList: TypeAlias = list[
    "capo_mediapackagev2.types.channel_group_list_configuration.ChannelGroupListConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChannelGroupsList:
    import capo_mediapackagev2.types.channel_group_list_configuration

    out: ChannelGroupsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediapackagev2.types.channel_group_list_configuration._deserialize_json(
                item
            )
        )
    return out
