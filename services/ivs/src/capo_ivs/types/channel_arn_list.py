"""Generated from Smithy shape ``com.amazonaws.ivs#ChannelArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.channel_arn

ChannelArnList: TypeAlias = list["capo_ivs.types.channel_arn.ChannelArn"]


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelArnList) -> list:
    return list(value)
