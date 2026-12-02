"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectRouteList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_connect_route

SseConnectRouteList: TypeAlias = list[
    "capo_networkmanager.types.sse_connect_route.SseConnectRoute"
]


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectRouteList) -> list:
    import capo_networkmanager.types.sse_connect_route

    out: list = []
    for item in value:
        out.append(capo_networkmanager.types.sse_connect_route.serialize_json(item))
    return out


def deserialize_json(data: list) -> SseConnectRouteList:
    import capo_networkmanager.types.sse_connect_route

    out: SseConnectRouteList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.sse_connect_route.deserialize_json(item))
    return out
