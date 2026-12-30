"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseRegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_connect_sse_region

SseRegionList: TypeAlias = list[
    "capo_networkmanager.types.sse_connect_sse_region.SseConnectSseRegion"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> SseRegionList:
    import capo_networkmanager.types.sse_connect_sse_region

    out: SseRegionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.sse_connect_sse_region.deserialize_json(item)
        )
    return out
