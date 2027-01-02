"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeleteConnectPeerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer_id


class DeleteConnectPeerRequest(TypedDict, closed=True):
    connect_peer_id: "capo_networkmanager.types.connect_peer_id.ConnectPeerId"
    """<p>The ID of the deleted Connect peer.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteConnectPeerRequest) -> dict:
    out: dict = {}
    return out
