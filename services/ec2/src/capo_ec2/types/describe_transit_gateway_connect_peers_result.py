"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeTransitGatewayConnectPeersResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_connect_peer_list


class DescribeTransitGatewayConnectPeersResult(TypedDict, closed=True):
    transit_gateway_connect_peers: NotRequired[
        "capo_ec2.types.transit_gateway_connect_peer_list.TransitGatewayConnectPeerList"
    ]
    """<p>Information about the Connect peers.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeTransitGatewayConnectPeersResult:
    out: DescribeTransitGatewayConnectPeersResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_connect_peers = el.find("transitGatewayConnectPeerSet")
    if child_transit_gateway_connect_peers is not None:
        import capo_ec2.types.transit_gateway_connect_peer_list

        out["transit_gateway_connect_peers"] = (
            capo_ec2.types.transit_gateway_connect_peer_list._deserialize_ec2_query(
                child_transit_gateway_connect_peers
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
