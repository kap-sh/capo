"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkResourceCountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.network_resource_count

NetworkResourceCountList: TypeAlias = list[
    "capo_networkmanager.types.network_resource_count.NetworkResourceCount"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkResourceCountList:
    import capo_networkmanager.types.network_resource_count

    out: NetworkResourceCountList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.network_resource_count._deserialize_json(item)
        )
    return out
