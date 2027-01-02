"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectPeerSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer_summary

ConnectPeerSummaryList: TypeAlias = list[
    "capo_networkmanager.types.connect_peer_summary.ConnectPeerSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectPeerSummaryList:
    import capo_networkmanager.types.connect_peer_summary

    out: ConnectPeerSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.connect_peer_summary._deserialize_json(item)
        )
    return out
