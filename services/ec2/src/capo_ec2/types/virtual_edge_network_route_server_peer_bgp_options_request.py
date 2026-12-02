"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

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
def serialize_ec2_query(
    value: VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "peer_asn" in value:
        pairs.append((f"{key_prefix}PeerAsn", str(value["peer_asn"])))
    if "peer_liveness_detection" in value:
        import capo_ec2.types.virtual_edge_network_route_server_peer_liveness_detection

        capo_ec2.types.virtual_edge_network_route_server_peer_liveness_detection.serialize_ec2_query(
            value["peer_liveness_detection"],
            pairs,
            f"{key_prefix}PeerLivenessDetection",
        )
    if "bfd_configuration" in value:
        import capo_ec2.types.virtual_edge_network_route_server_peer_bfd_configuration_request

        capo_ec2.types.virtual_edge_network_route_server_peer_bfd_configuration_request.serialize_ec2_query(
            value["bfd_configuration"], pairs, f"{key_prefix}BfdConfiguration"
        )


def deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest:
    out: VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest = {}  # type: ignore[typeddict-item]
    child_peer_asn = el.find("PeerAsn")
    if child_peer_asn is not None:
        out["peer_asn"] = int(child_peer_asn.text or "")
    child_peer_liveness_detection = el.find("PeerLivenessDetection")
    if child_peer_liveness_detection is not None:
        import capo_ec2.types.virtual_edge_network_route_server_peer_liveness_detection

        out["peer_liveness_detection"] = (
            capo_ec2.types.virtual_edge_network_route_server_peer_liveness_detection.deserialize_ec2_query(
                child_peer_liveness_detection
            )
        )
    child_bfd_configuration = el.find("BfdConfiguration")
    if child_bfd_configuration is not None:
        import capo_ec2.types.virtual_edge_network_route_server_peer_bfd_configuration_request

        out["bfd_configuration"] = (
            capo_ec2.types.virtual_edge_network_route_server_peer_bfd_configuration_request.deserialize_ec2_query(
                child_bfd_configuration
            )
        )
    return out
