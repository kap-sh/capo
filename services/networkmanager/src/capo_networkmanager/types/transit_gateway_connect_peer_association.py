"""Generated from Smithy shape ``com.amazonaws.networkmanager#TransitGatewayConnectPeerAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.device_id
    import capo_networkmanager.types.global_network_id
    import capo_networkmanager.types.link_id
    import capo_networkmanager.types.transit_gateway_connect_peer_arn
    import capo_networkmanager.types.transit_gateway_connect_peer_association_state


class TransitGatewayConnectPeerAssociation(TypedDict, closed=True):
    transit_gateway_connect_peer_arn: NotRequired[
        "capo_networkmanager.types.transit_gateway_connect_peer_arn.TransitGatewayConnectPeerArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the transit gateway Connect peer.</p>"""
    global_network_id: NotRequired[
        "capo_networkmanager.types.global_network_id.GlobalNetworkId"
    ]
    """<p>The ID of the global network.</p>"""
    device_id: NotRequired["capo_networkmanager.types.device_id.DeviceId"]
    """<p>The ID of the device.</p>"""
    link_id: NotRequired["capo_networkmanager.types.link_id.LinkId"]
    """<p>The ID of the link.</p>"""
    state: NotRequired[
        "capo_networkmanager.types.transit_gateway_connect_peer_association_state.TransitGatewayConnectPeerAssociationState"
    ]
    """<p>The state of the association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TransitGatewayConnectPeerAssociation:
    out: TransitGatewayConnectPeerAssociation = {}  # type: ignore[typeddict-item]
    if data.get("TransitGatewayConnectPeerArn") is not None:
        out["transit_gateway_connect_peer_arn"] = data["TransitGatewayConnectPeerArn"]
    if data.get("GlobalNetworkId") is not None:
        out["global_network_id"] = data["GlobalNetworkId"]
    if data.get("DeviceId") is not None:
        out["device_id"] = data["DeviceId"]
    if data.get("LinkId") is not None:
        out["link_id"] = data["LinkId"]
    if data.get("State") is not None:
        import capo_networkmanager.types.transit_gateway_connect_peer_association_state

        out["state"] = (
            capo_networkmanager.types.transit_gateway_connect_peer_association_state._deserialize_json(
                data["State"]
            )
        )
    return out
