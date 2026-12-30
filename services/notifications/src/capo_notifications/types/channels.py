"""Generated from Smithy shape ``com.amazonaws.notifications#Channels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.channel_arn

Channels: TypeAlias = list["capo_notifications.types.channel_arn.ChannelArn"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Channels:
    return [item for item in data if item is not None]
