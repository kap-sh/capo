"""Generated from Smithy shape ``com.amazonaws.mediapackage#__listOfChannel``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackage.types.channel

__listOfChannel: TypeAlias = list["capo_mediapackage.types.channel.Channel"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfChannel:
    import capo_mediapackage.types.channel

    out: __listOfChannel = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediapackage.types.channel._deserialize_json(item))
    return out


def _redact_sensitive(value: __listOfChannel) -> list[Any]:
    import capo_mediapackage.types.channel

    return [capo_mediapackage.types.channel._redact_sensitive(item) for item in value]
