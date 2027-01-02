"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_output

RouterOutputList: TypeAlias = list["capo_mediaconnect.types.router_output.RouterOutput"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouterOutputList:
    import capo_mediaconnect.types.router_output

    out: RouterOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.router_output._deserialize_json(item))
    return out
