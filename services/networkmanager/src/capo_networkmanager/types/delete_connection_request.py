"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeleteConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connection_id
    import capo_networkmanager.types.global_network_id


class DeleteConnectionRequest(TypedDict, closed=True):
    global_network_id: "capo_networkmanager.types.global_network_id.GlobalNetworkId"
    """<p>The ID of the global network.</p>"""
    connection_id: "capo_networkmanager.types.connection_id.ConnectionId"
    """<p>The ID of the connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteConnectionRequest) -> dict:
    out: dict = {}
    return out
