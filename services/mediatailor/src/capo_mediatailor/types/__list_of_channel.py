"""Generated from Smithy shape ``com.amazonaws.mediatailor#__listOfChannel``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.channel

__listOfChannel: TypeAlias = list["capo_mediatailor.types.channel.Channel"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfChannel:
    import capo_mediatailor.types.channel

    out: __listOfChannel = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediatailor.types.channel._deserialize_json(item))
    return out
