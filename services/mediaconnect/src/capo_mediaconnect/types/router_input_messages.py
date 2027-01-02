"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterInputMessages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_input_message

RouterInputMessages: TypeAlias = list[
    "capo_mediaconnect.types.router_input_message.RouterInputMessage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouterInputMessages:
    import capo_mediaconnect.types.router_input_message

    out: RouterInputMessages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.router_input_message._deserialize_json(item))
    return out
