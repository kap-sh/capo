"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVirtualEdgeNetworkRouteServerPeersResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_route_server_peer_list


class DescribeVirtualEdgeNetworkRouteServerPeersResult(TypedDict, closed=True):
    virtual_edge_network_route_server_peers: NotRequired[
        "capo_ec2.types.virtual_edge_network_route_server_peer_list.VirtualEdgeNetworkRouteServerPeerList"
    ]
    """<p>Information about the route server peers.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: DescribeVirtualEdgeNetworkRouteServerPeersResult,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "virtual_edge_network_route_server_peers" in value:
        import capo_ec2.types.virtual_edge_network_route_server_peer_list

        capo_ec2.types.virtual_edge_network_route_server_peer_list.serialize_ec2_query(
            value["virtual_edge_network_route_server_peers"],
            pairs,
            f"{key_prefix}VirtualEdgeNetworkRouteServerPeerSet",
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))


def deserialize_ec2_query(
    el: Element,
) -> DescribeVirtualEdgeNetworkRouteServerPeersResult:
    out: DescribeVirtualEdgeNetworkRouteServerPeersResult = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_route_server_peers = el.find(
        "virtualEdgeNetworkRouteServerPeerSet"
    )
    if child_virtual_edge_network_route_server_peers is not None:
        import capo_ec2.types.virtual_edge_network_route_server_peer_list

        out["virtual_edge_network_route_server_peers"] = (
            capo_ec2.types.virtual_edge_network_route_server_peer_list.deserialize_ec2_query(
                child_virtual_edge_network_route_server_peers
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
