"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ListedRouterNetworkInterfaceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.listed_router_network_interface

ListedRouterNetworkInterfaceList: TypeAlias = list[
    "capo_mediaconnect.types.listed_router_network_interface.ListedRouterNetworkInterface"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListedRouterNetworkInterfaceList:
    import capo_mediaconnect.types.listed_router_network_interface

    out: ListedRouterNetworkInterfaceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediaconnect.types.listed_router_network_interface._deserialize_json(
                item
            )
        )
    return out
