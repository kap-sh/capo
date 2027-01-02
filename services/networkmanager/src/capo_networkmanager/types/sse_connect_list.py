"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_connect

SseConnectList: TypeAlias = list["capo_networkmanager.types.sse_connect.SseConnect"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SseConnectList:
    import capo_networkmanager.types.sse_connect

    out: SseConnectList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.sse_connect._deserialize_json(item))
    return out
