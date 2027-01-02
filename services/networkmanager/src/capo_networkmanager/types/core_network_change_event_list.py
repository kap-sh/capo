"""Generated from Smithy shape ``com.amazonaws.networkmanager#CoreNetworkChangeEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_change_event

CoreNetworkChangeEventList: TypeAlias = list[
    "capo_networkmanager.types.core_network_change_event.CoreNetworkChangeEvent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CoreNetworkChangeEventList:
    import capo_networkmanager.types.core_network_change_event

    out: CoreNetworkChangeEventList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.core_network_change_event._deserialize_json(item)
        )
    return out
