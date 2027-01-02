"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateConnectPeerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer


class CreateConnectPeerResponse(TypedDict, closed=True):
    connect_peer: NotRequired["capo_networkmanager.types.connect_peer.ConnectPeer"]
    """<p>The response to the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateConnectPeerResponse:
    out: CreateConnectPeerResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectPeer") is not None:
        import capo_networkmanager.types.connect_peer

        out["connect_peer"] = capo_networkmanager.types.connect_peer._deserialize_json(
            data["ConnectPeer"]
        )
    return out
