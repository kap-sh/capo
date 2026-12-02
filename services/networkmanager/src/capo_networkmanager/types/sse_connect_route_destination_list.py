"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectRouteDestinationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_connect_route_destination

SseConnectRouteDestinationList: TypeAlias = list[
    "capo_networkmanager.types.sse_connect_route_destination.SseConnectRouteDestination"
]


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectRouteDestinationList) -> list:
    import capo_networkmanager.types.sse_connect_route_destination

    out: list = []
    for item in value:
        out.append(
            capo_networkmanager.types.sse_connect_route_destination.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> SseConnectRouteDestinationList:
    import capo_networkmanager.types.sse_connect_route_destination

    out: SseConnectRouteDestinationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.sse_connect_route_destination.deserialize_json(
                item
            )
        )
    return out
