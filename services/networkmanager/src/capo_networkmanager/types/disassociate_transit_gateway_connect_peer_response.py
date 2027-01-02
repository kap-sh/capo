"""Generated from Smithy shape ``com.amazonaws.networkmanager#DisassociateTransitGatewayConnectPeerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.transit_gateway_connect_peer_association


class DisassociateTransitGatewayConnectPeerResponse(TypedDict, closed=True):
    transit_gateway_connect_peer_association: NotRequired[
        "capo_networkmanager.types.transit_gateway_connect_peer_association.TransitGatewayConnectPeerAssociation"
    ]
    """<p>The transit gateway Connect peer association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateTransitGatewayConnectPeerResponse:
    out: DisassociateTransitGatewayConnectPeerResponse = {}  # type: ignore[typeddict-item]
    if data.get("TransitGatewayConnectPeerAssociation") is not None:
        import capo_networkmanager.types.transit_gateway_connect_peer_association

        out["transit_gateway_connect_peer_association"] = (
            capo_networkmanager.types.transit_gateway_connect_peer_association._deserialize_json(
                data["TransitGatewayConnectPeerAssociation"]
            )
        )
    return out
