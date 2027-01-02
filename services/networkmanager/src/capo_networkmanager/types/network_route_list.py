"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkRouteList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.network_route

NetworkRouteList: TypeAlias = list[
    "capo_networkmanager.types.network_route.NetworkRoute"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkRouteList:
    import capo_networkmanager.types.network_route

    out: NetworkRouteList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.network_route._deserialize_json(item))
    return out
