"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfChannelAlert``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.channel_alert

__listOfChannelAlert: TypeAlias = list[
    "capo_medialive.types.channel_alert.ChannelAlert"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfChannelAlert:
    import capo_medialive.types.channel_alert

    out: __listOfChannelAlert = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.channel_alert._deserialize_json(item))
    return out
