"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkRouteServerPeer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.long
    import capo_ec2.types.secondary_subnet_id
    import capo_ec2.types.string
    import capo_ec2.types.tag_list
    import capo_ec2.types.virtual_edge_network_route_server_peer_bgp_options
    import capo_ec2.types.virtual_edge_network_route_server_peer_endpoint
    import capo_ec2.types.virtual_edge_network_route_server_peer_id
    import capo_ec2.types.virtual_edge_network_route_server_peer_state


class VirtualEdgeNetworkRouteServerPeer(TypedDict, closed=True):
    virtual_edge_network_route_server_peer_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_route_server_peer_id.VirtualEdgeNetworkRouteServerPeerId"
    ]
    """<p>The ID of the route server peer.</p>"""
    virtual_edge_network_route_server_peer_arn: NotRequired[
        "capo_ec2.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) of the route server peer.</p>"""
    secondary_subnet_id: NotRequired[
        "capo_ec2.types.secondary_subnet_id.SecondarySubnetId"
    ]
    """<p>The ID of the secondary subnet.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the route server peer.</p>"""
    availability_zone_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Availability Zone of the route server peer.</p>"""
    availability_zone: NotRequired["capo_ec2.types.string.String"]
    """<p>The Availability Zone of the route server peer.</p>"""
    amazon_side_asn: NotRequired["capo_ec2.types.long.Long"]
    """<p>The autonomous system number (ASN) for the Amazon side of the BGP session.</p>"""
    ipv4_peer_address_range: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block of the instance IP addresses that are authorized to establish BGP sessions with the route server endpoint.</p>"""
    ipv6_peer_address_range: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR block of the instance IP addresses that are authorized to establish BGP sessions with the route server endpoint.</p>"""
    bgp_options: NotRequired[
        "capo_ec2.types.virtual_edge_network_route_server_peer_bgp_options.VirtualEdgeNetworkRouteServerPeerBgpOptions"
    ]
    """<p>The BGP options for the route server peer.</p>"""
    state: NotRequired[
        "capo_ec2.types.virtual_edge_network_route_server_peer_state.VirtualEdgeNetworkRouteServerPeerState"
    ]
    """<p>The state of the route server peer.</p>"""
    state_reason: NotRequired["capo_ec2.types.string.String"]
    """<p>The reason for the current state of the route server peer.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the route server peer.</p>"""
    route_server_endpoint: NotRequired[
        "capo_ec2.types.virtual_edge_network_route_server_peer_endpoint.VirtualEdgeNetworkRouteServerPeerEndpoint"
    ]
    """<p>The route server endpoint that the route server peer connects to.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkRouteServerPeer:
    out: VirtualEdgeNetworkRouteServerPeer = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_route_server_peer_id = el.find(
        "virtualEdgeNetworkRouteServerPeerId"
    )
    if child_virtual_edge_network_route_server_peer_id is not None:
        out["virtual_edge_network_route_server_peer_id"] = str(
            child_virtual_edge_network_route_server_peer_id.text or ""
        )
    child_virtual_edge_network_route_server_peer_arn = el.find(
        "virtualEdgeNetworkRouteServerPeerArn"
    )
    if child_virtual_edge_network_route_server_peer_arn is not None:
        out["virtual_edge_network_route_server_peer_arn"] = str(
            child_virtual_edge_network_route_server_peer_arn.text or ""
        )
    child_secondary_subnet_id = el.find("secondarySubnetId")
    if child_secondary_subnet_id is not None:
        out["secondary_subnet_id"] = str(child_secondary_subnet_id.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    child_availability_zone_id = el.find("availabilityZoneId")
    if child_availability_zone_id is not None:
        out["availability_zone_id"] = str(child_availability_zone_id.text or "")
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_amazon_side_asn = el.find("amazonSideAsn")
    if child_amazon_side_asn is not None:
        out["amazon_side_asn"] = int(child_amazon_side_asn.text or "")
    child_ipv4_peer_address_range = el.find("ipv4PeerAddressRange")
    if child_ipv4_peer_address_range is not None:
        out["ipv4_peer_address_range"] = str(child_ipv4_peer_address_range.text or "")
    child_ipv6_peer_address_range = el.find("ipv6PeerAddressRange")
    if child_ipv6_peer_address_range is not None:
        out["ipv6_peer_address_range"] = str(child_ipv6_peer_address_range.text or "")
    child_bgp_options = el.find("bgpOptions")
    if child_bgp_options is not None:
        import capo_ec2.types.virtual_edge_network_route_server_peer_bgp_options

        out["bgp_options"] = (
            capo_ec2.types.virtual_edge_network_route_server_peer_bgp_options._deserialize_ec2_query(
                child_bgp_options
            )
        )
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.virtual_edge_network_route_server_peer_state

        out["state"] = (
            capo_ec2.types.virtual_edge_network_route_server_peer_state._deserialize_ec2_query(
                child_state
            )
        )
    child_state_reason = el.find("stateReason")
    if child_state_reason is not None:
        out["state_reason"] = str(child_state_reason.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_route_server_endpoint = el.find("routeServerEndpoint")
    if child_route_server_endpoint is not None:
        import capo_ec2.types.virtual_edge_network_route_server_peer_endpoint

        out["route_server_endpoint"] = (
            capo_ec2.types.virtual_edge_network_route_server_peer_endpoint._deserialize_ec2_query(
                child_route_server_endpoint
            )
        )
    return out
