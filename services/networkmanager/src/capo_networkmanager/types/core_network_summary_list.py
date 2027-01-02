"""Generated from Smithy shape ``com.amazonaws.networkmanager#CoreNetworkSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network_summary

CoreNetworkSummaryList: TypeAlias = list[
    "capo_networkmanager.types.core_network_summary.CoreNetworkSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CoreNetworkSummaryList:
    import capo_networkmanager.types.core_network_summary

    out: CoreNetworkSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.core_network_summary._deserialize_json(item)
        )
    return out
