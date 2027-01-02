"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkRouteDestinationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.network_route_destination

NetworkRouteDestinationList: TypeAlias = list[
    "capo_networkmanager.types.network_route_destination.NetworkRouteDestination"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkRouteDestinationList:
    import capo_networkmanager.types.network_route_destination

    out: NetworkRouteDestinationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.network_route_destination._deserialize_json(item)
        )
    return out
