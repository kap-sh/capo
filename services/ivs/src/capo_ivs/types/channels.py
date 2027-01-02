"""Generated from Smithy shape ``com.amazonaws.ivs#Channels``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.channel

Channels: TypeAlias = list["capo_ivs.types.channel.Channel"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Channels:
    import capo_ivs.types.channel

    out: Channels = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs.types.channel._deserialize_json(item))
    return out


def _redact_sensitive(value: Channels) -> list[Any]:
    import capo_ivs.types.channel

    return [capo_ivs.types.channel._redact_sensitive(item) for item in value]
