"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListConnectPeersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer_summary_list
    import capo_networkmanager.types.next_token


class ListConnectPeersResponse(TypedDict, closed=True):
    connect_peers: NotRequired[
        "capo_networkmanager.types.connect_peer_summary_list.ConnectPeerSummaryList"
    ]
    """<p>Describes the Connect peers.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConnectPeersResponse:
    out: ListConnectPeersResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectPeers") is not None:
        import capo_networkmanager.types.connect_peer_summary_list

        out["connect_peers"] = (
            capo_networkmanager.types.connect_peer_summary_list._deserialize_json(
                data["ConnectPeers"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
