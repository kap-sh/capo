"""Generated from Smithy shape ``com.amazonaws.managedblockchain#NodeFabricAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.string


class NodeFabricAttributes(TypedDict, closed=True):
    peer_endpoint: NotRequired["capo_managedblockchain.types.string.String"]
    """<p>The endpoint that identifies the peer node for all services except peer channel-based event services.</p>"""
    peer_event_endpoint: NotRequired["capo_managedblockchain.types.string.String"]
    """<p>The endpoint that identifies the peer node for peer channel-based event services.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NodeFabricAttributes:
    out: NodeFabricAttributes = {}  # type: ignore[typeddict-item]
    if data.get("PeerEndpoint") is not None:
        out["peer_endpoint"] = data["PeerEndpoint"]
    if data.get("PeerEventEndpoint") is not None:
        out["peer_event_endpoint"] = data["PeerEventEndpoint"]
    return out
