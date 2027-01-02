"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#ChannelModeratorArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.chime_arn

ChannelModeratorArns: TypeAlias = list[
    "capo_chime_sdk_messaging.types.chime_arn.ChimeArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelModeratorArns) -> list:
    return list(value)
