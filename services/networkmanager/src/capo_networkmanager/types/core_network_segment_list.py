"""Generated from Smithy shape ``com.amazonaws.networkmanager#CoreNetworkSegmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_segment

CoreNetworkSegmentList: TypeAlias = list[
    "capo_networkmanager.types.core_network_segment.CoreNetworkSegment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CoreNetworkSegmentList:
    import capo_networkmanager.types.core_network_segment

    out: CoreNetworkSegmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.core_network_segment._deserialize_json(item)
        )
    return out
