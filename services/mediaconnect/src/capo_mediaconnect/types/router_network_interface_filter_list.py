"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterNetworkInterfaceFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_network_interface_filter

RouterNetworkInterfaceFilterList: TypeAlias = list[
    "capo_mediaconnect.types.router_network_interface_filter.RouterNetworkInterfaceFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouterNetworkInterfaceFilterList) -> list:
    import capo_mediaconnect.types.router_network_interface_filter

    out: list = []
    for item in value:
        out.append(
            capo_mediaconnect.types.router_network_interface_filter._serialize_json(
                item
            )
        )
    return out
