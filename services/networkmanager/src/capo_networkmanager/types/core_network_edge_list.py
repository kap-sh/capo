"""Generated from Smithy shape ``com.amazonaws.networkmanager#CoreNetworkEdgeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_edge

CoreNetworkEdgeList: TypeAlias = list[
    "capo_networkmanager.types.core_network_edge.CoreNetworkEdge"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CoreNetworkEdgeList:
    import capo_networkmanager.types.core_network_edge

    out: CoreNetworkEdgeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.core_network_edge._deserialize_json(item))
    return out
