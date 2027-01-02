"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boxed_long
    import capo_ec2.types.virtual_edge_network_route_server_peer_bfd_configuration_request
    import capo_ec2.types.virtual_edge_network_route_server_peer_liveness_detection


class VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest(TypedDict, closed=True):
    peer_asn: NotRequired["capo_ec2.types.boxed_long.BoxedLong"]
    """<p>The autonomous system number (ASN) of the peer. The ASN must be a private ASN in the range 64512-65534 or 4200000000-4294967294.</p>"""
    peer_liveness_detection: NotRequired[
        "capo_ec2.types.virtual_edge_network_route_server_peer_liveness_detection.VirtualEdgeNetworkRouteServerPeerLivenessDetection"
    ]
    """<p>The method used to detect whether the peer is available. The default is <code>bgp-keepalive</code>.</p>"""
    bfd_configuration: NotRequired[
        "capo_ec2.types.virtual_edge_network_route_server_peer_bfd_configuration_request.VirtualEdgeNetworkRouteServerPeerBfdConfigurationRequest"
    ]
    """<p>The BFD configuration for the peer. You can specify this only when <code>PeerLivenessDetection</code> is <code>bfd</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "peer_asn" in value:
        pairs.append((f"{key_prefix}PeerAsn", str(value["peer_asn"])))
    if "peer_liveness_detection" in value:
        import capo_ec2.types.virtual_edge_network_route_server_peer_liveness_detection

        capo_ec2.types.virtual_edge_network_route_server_peer_liveness_detection._serialize_ec2_query(
            value["peer_liveness_detection"],
            pairs,
            f"{key_prefix}PeerLivenessDetection",
        )
    if "bfd_configuration" in value:
        import capo_ec2.types.virtual_edge_network_route_server_peer_bfd_configuration_request

        capo_ec2.types.virtual_edge_network_route_server_peer_bfd_configuration_request._serialize_ec2_query(
            value["bfd_configuration"], pairs, f"{key_prefix}BfdConfiguration"
        )
