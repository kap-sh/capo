"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_input

RouterInputList: TypeAlias = list["capo_mediaconnect.types.router_input.RouterInput"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouterInputList:
    import capo_mediaconnect.types.router_input

    out: RouterInputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.router_input._deserialize_json(item))
    return out
