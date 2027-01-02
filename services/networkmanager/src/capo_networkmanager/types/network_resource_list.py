"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.network_resource

NetworkResourceList: TypeAlias = list[
    "capo_networkmanager.types.network_resource.NetworkResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkResourceList:
    import capo_networkmanager.types.network_resource

    out: NetworkResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.network_resource._deserialize_json(item))
    return out
