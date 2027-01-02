"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteTransitGatewayConnectPeerResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_connect_peer


class DeleteTransitGatewayConnectPeerResult(TypedDict, closed=True):
    transit_gateway_connect_peer: NotRequired[
        "capo_ec2.types.transit_gateway_connect_peer.TransitGatewayConnectPeer"
    ]
    """<p>Information about the deleted Connect peer.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteTransitGatewayConnectPeerResult:
    out: DeleteTransitGatewayConnectPeerResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_connect_peer = el.find("transitGatewayConnectPeer")
    if child_transit_gateway_connect_peer is not None:
        import capo_ec2.types.transit_gateway_connect_peer

        out["transit_gateway_connect_peer"] = (
            capo_ec2.types.transit_gateway_connect_peer._deserialize_ec2_query(
                child_transit_gateway_connect_peer
            )
        )
    return out
