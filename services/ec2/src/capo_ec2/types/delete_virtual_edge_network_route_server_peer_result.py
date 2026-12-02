"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteVirtualEdgeNetworkRouteServerPeerResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_route_server_peer


class DeleteVirtualEdgeNetworkRouteServerPeerResult(TypedDict, closed=True):
    virtual_edge_network_route_server_peer: NotRequired[
        "capo_ec2.types.virtual_edge_network_route_server_peer.VirtualEdgeNetworkRouteServerPeer"
    ]
    """<p>Information about the route server peer.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: DeleteVirtualEdgeNetworkRouteServerPeerResult,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "virtual_edge_network_route_server_peer" in value:
        import capo_ec2.types.virtual_edge_network_route_server_peer

        capo_ec2.types.virtual_edge_network_route_server_peer.serialize_ec2_query(
            value["virtual_edge_network_route_server_peer"],
            pairs,
            f"{key_prefix}VirtualEdgeNetworkRouteServerPeer",
        )
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))


def deserialize_ec2_query(el: Element) -> DeleteVirtualEdgeNetworkRouteServerPeerResult:
    out: DeleteVirtualEdgeNetworkRouteServerPeerResult = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_route_server_peer = el.find(
        "virtualEdgeNetworkRouteServerPeer"
    )
    if child_virtual_edge_network_route_server_peer is not None:
        import capo_ec2.types.virtual_edge_network_route_server_peer

        out["virtual_edge_network_route_server_peer"] = (
            capo_ec2.types.virtual_edge_network_route_server_peer.deserialize_ec2_query(
                child_virtual_edge_network_route_server_peer
            )
        )
    child_client_token = el.find("clientToken")
    if child_client_token is not None:
        out["client_token"] = str(child_client_token.text or "")
    return out
