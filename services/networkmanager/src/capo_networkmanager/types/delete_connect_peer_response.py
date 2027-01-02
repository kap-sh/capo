"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeleteConnectPeerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer


class DeleteConnectPeerResponse(TypedDict, closed=True):
    connect_peer: NotRequired["capo_networkmanager.types.connect_peer.ConnectPeer"]
    """<p>Information about the deleted Connect peer.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteConnectPeerResponse:
    out: DeleteConnectPeerResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectPeer") is not None:
        import capo_networkmanager.types.connect_peer

        out["connect_peer"] = capo_networkmanager.types.connect_peer._deserialize_json(
            data["ConnectPeer"]
        )
    return out
