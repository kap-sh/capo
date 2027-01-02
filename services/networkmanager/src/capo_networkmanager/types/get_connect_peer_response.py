"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetConnectPeerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer


class GetConnectPeerResponse(TypedDict, closed=True):
    connect_peer: NotRequired["capo_networkmanager.types.connect_peer.ConnectPeer"]
    """<p>Returns information about a core network Connect peer.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetConnectPeerResponse:
    out: GetConnectPeerResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectPeer") is not None:
        import capo_networkmanager.types.connect_peer

        out["connect_peer"] = capo_networkmanager.types.connect_peer._deserialize_json(
            data["ConnectPeer"]
        )
    return out
