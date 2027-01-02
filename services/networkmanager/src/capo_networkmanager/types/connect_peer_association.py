"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectPeerAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer_association_state
    import capo_networkmanager.types.connect_peer_id
    import capo_networkmanager.types.device_id
    import capo_networkmanager.types.global_network_id
    import capo_networkmanager.types.link_id


class ConnectPeerAssociation(TypedDict, closed=True):
    connect_peer_id: NotRequired[
        "capo_networkmanager.types.connect_peer_id.ConnectPeerId"
    ]
    """<p>The ID of the Connect peer.</p>"""
    global_network_id: NotRequired[
        "capo_networkmanager.types.global_network_id.GlobalNetworkId"
    ]
    """<p>The ID of the global network.</p>"""
    device_id: NotRequired["capo_networkmanager.types.device_id.DeviceId"]
    """<p>The ID of the device to connect to.</p>"""
    link_id: NotRequired["capo_networkmanager.types.link_id.LinkId"]
    """<p>The ID of the link.</p>"""
    state: NotRequired[
        "capo_networkmanager.types.connect_peer_association_state.ConnectPeerAssociationState"
    ]
    """<p>The state of the Connect peer association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectPeerAssociation:
    out: ConnectPeerAssociation = {}  # type: ignore[typeddict-item]
    if data.get("ConnectPeerId") is not None:
        out["connect_peer_id"] = data["ConnectPeerId"]
    if data.get("GlobalNetworkId") is not None:
        out["global_network_id"] = data["GlobalNetworkId"]
    if data.get("DeviceId") is not None:
        out["device_id"] = data["DeviceId"]
    if data.get("LinkId") is not None:
        out["link_id"] = data["LinkId"]
    if data.get("State") is not None:
        import capo_networkmanager.types.connect_peer_association_state

        out["state"] = (
            capo_networkmanager.types.connect_peer_association_state._deserialize_json(
                data["State"]
            )
        )
    return out
