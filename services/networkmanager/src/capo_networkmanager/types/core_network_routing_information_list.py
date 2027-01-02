"""Generated from Smithy shape ``com.amazonaws.networkmanager#CoreNetworkRoutingInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_routing_information

CoreNetworkRoutingInformationList: TypeAlias = list[
    "capo_networkmanager.types.core_network_routing_information.CoreNetworkRoutingInformation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CoreNetworkRoutingInformationList:
    import capo_networkmanager.types.core_network_routing_information

    out: CoreNetworkRoutingInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.core_network_routing_information._deserialize_json(
                item
            )
        )
    return out
