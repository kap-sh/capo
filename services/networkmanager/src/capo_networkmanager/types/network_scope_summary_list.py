"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkScopeSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.network_scope_summary

NetworkScopeSummaryList: TypeAlias = list[
    "capo_networkmanager.types.network_scope_summary.NetworkScopeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkScopeSummaryList:
    import capo_networkmanager.types.network_scope_summary

    out: NetworkScopeSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.network_scope_summary._deserialize_json(item)
        )
    return out
