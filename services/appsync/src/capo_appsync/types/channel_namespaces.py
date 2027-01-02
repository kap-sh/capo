"""Generated from Smithy shape ``com.amazonaws.appsync#ChannelNamespaces``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.channel_namespace

ChannelNamespaces: TypeAlias = list[
    "capo_appsync.types.channel_namespace.ChannelNamespace"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChannelNamespaces:
    import capo_appsync.types.channel_namespace

    out: ChannelNamespaces = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appsync.types.channel_namespace._deserialize_json(item))
    return out
