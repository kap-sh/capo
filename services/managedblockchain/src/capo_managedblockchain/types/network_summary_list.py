"""Generated from Smithy shape ``com.amazonaws.managedblockchain#NetworkSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_managedblockchain.types.network_summary

NetworkSummaryList: TypeAlias = list[
    "capo_managedblockchain.types.network_summary.NetworkSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkSummaryList:
    import capo_managedblockchain.types.network_summary

    out: NetworkSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_managedblockchain.types.network_summary._deserialize_json(item))
    return out
