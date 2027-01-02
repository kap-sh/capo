"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterNetworkInterfaceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_network_interface

RouterNetworkInterfaceList: TypeAlias = list[
    "capo_mediaconnect.types.router_network_interface.RouterNetworkInterface"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouterNetworkInterfaceList:
    import capo_mediaconnect.types.router_network_interface

    out: RouterNetworkInterfaceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.router_network_interface._deserialize_json(item)
        )
    return out
