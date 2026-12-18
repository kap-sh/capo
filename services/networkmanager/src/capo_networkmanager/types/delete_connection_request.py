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
def serialize_json(value: DeleteConnectionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteConnectionRequest:
    out: DeleteConnectionRequest = {}  # type: ignore[typeddict-item]
    if data.get("GlobalNetworkId") is not None:
        out["global_network_id"] = data["GlobalNetworkId"]
    else:
        out["global_network_id"] = ""
    if data.get("ConnectionId") is not None:
        out["connection_id"] = data["ConnectionId"]
    else:
        out["connection_id"] = ""
    return out
