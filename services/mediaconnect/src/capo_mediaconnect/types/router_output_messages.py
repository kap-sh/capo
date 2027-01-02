"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterOutputMessages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_output_message

RouterOutputMessages: TypeAlias = list[
    "capo_mediaconnect.types.router_output_message.RouterOutputMessage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouterOutputMessages:
    import capo_mediaconnect.types.router_output_message

    out: RouterOutputMessages = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.router_output_message._deserialize_json(item)
        )
    return out
