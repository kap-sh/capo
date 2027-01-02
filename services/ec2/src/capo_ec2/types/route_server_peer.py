"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerPeer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.network_interface_id
    import capo_ec2.types.route_server_bfd_status
    import capo_ec2.types.route_server_bgp_options
    import capo_ec2.types.route_server_bgp_status
    import capo_ec2.types.route_server_endpoint_id
    import capo_ec2.types.route_server_id
    import capo_ec2.types.route_server_peer_id
    import capo_ec2.types.route_server_peer_state
    import capo_ec2.types.string
    import capo_ec2.types.subnet_id
    import capo_ec2.types.tag_list
    import capo_ec2.types.vpc_id


class RouteServerPeer(TypedDict, closed=True):
    route_server_peer_id: NotRequired[
        "capo_ec2.types.route_server_peer_id.RouteServerPeerId"
    ]
    """<p>The unique identifier of the route server peer.</p>"""
    route_server_endpoint_id: NotRequired[
        "capo_ec2.types.route_server_endpoint_id.RouteServerEndpointId"
    ]
    """<p>The ID of the route server endpoint associated with this peer.</p>"""
    route_server_id: NotRequired["capo_ec2.types.route_server_id.RouteServerId"]
    """<p>The ID of the route server associated with this peer.</p>"""
    vpc_id: NotRequired["capo_ec2.types.vpc_id.VpcId"]
    """<p>The ID of the VPC containing the route server peer.</p>"""
    subnet_id: NotRequired["capo_ec2.types.subnet_id.SubnetId"]
    """<p>The ID of the subnet containing the route server peer.</p>"""
    state: NotRequired["capo_ec2.types.route_server_peer_state.RouteServerPeerState"]
    """<p>The current state of the route server peer.</p>"""
    failure_reason: NotRequired["capo_ec2.types.string.String"]
    """<p>The reason for any failure in peer creation or operation.</p>"""
    endpoint_eni_id: NotRequired[
        "capo_ec2.types.network_interface_id.NetworkInterfaceId"
    ]
    """<p>The ID of the Elastic network interface for the route server endpoint.</p>"""
    endpoint_eni_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The IP address of the Elastic network interface for the route server endpoint.</p>"""
    peer_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 address of the peer device.</p>"""
    bgp_options: NotRequired[
        "capo_ec2.types.route_server_bgp_options.RouteServerBgpOptions"
    ]
    """<p>The BGP configuration options for this peer, including ASN (Autonomous System Number) and BFD (Bidrectional Forwarding Detection) settings.</p>"""
    bgp_status: NotRequired[
        "capo_ec2.types.route_server_bgp_status.RouteServerBgpStatus"
    ]
    """<p>The current status of the BGP session with this peer.</p>"""
    bfd_status: NotRequired[
        "capo_ec2.types.route_server_bfd_status.RouteServerBfdStatus"
    ]
    """<p>The current status of the BFD session with this peer.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags assigned to the route server peer.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RouteServerPeer:
    out: RouteServerPeer = {}  # type: ignore[typeddict-item]
    child_route_server_peer_id = el.find("routeServerPeerId")
    if child_route_server_peer_id is not None:
        out["route_server_peer_id"] = str(child_route_server_peer_id.text or "")
    child_route_server_endpoint_id = el.find("routeServerEndpointId")
    if child_route_server_endpoint_id is not None:
        out["route_server_endpoint_id"] = str(child_route_server_endpoint_id.text or "")
    child_route_server_id = el.find("routeServerId")
    if child_route_server_id is not None:
        out["route_server_id"] = str(child_route_server_id.text or "")
    child_vpc_id = el.find("vpcId")
    if child_vpc_id is not None:
        out["vpc_id"] = str(child_vpc_id.text or "")
    child_subnet_id = el.find("subnetId")
    if child_subnet_id is not None:
        out["subnet_id"] = str(child_subnet_id.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.route_server_peer_state

        out["state"] = capo_ec2.types.route_server_peer_state._deserialize_ec2_query(
            child_state
        )
    child_failure_reason = el.find("failureReason")
    if child_failure_reason is not None:
        out["failure_reason"] = str(child_failure_reason.text or "")
    child_endpoint_eni_id = el.find("endpointEniId")
    if child_endpoint_eni_id is not None:
        out["endpoint_eni_id"] = str(child_endpoint_eni_id.text or "")
    child_endpoint_eni_address = el.find("endpointEniAddress")
    if child_endpoint_eni_address is not None:
        out["endpoint_eni_address"] = str(child_endpoint_eni_address.text or "")
    child_peer_address = el.find("peerAddress")
    if child_peer_address is not None:
        out["peer_address"] = str(child_peer_address.text or "")
    child_bgp_options = el.find("bgpOptions")
    if child_bgp_options is not None:
        import capo_ec2.types.route_server_bgp_options

        out["bgp_options"] = (
            capo_ec2.types.route_server_bgp_options._deserialize_ec2_query(
                child_bgp_options
            )
        )
    child_bgp_status = el.find("bgpStatus")
    if child_bgp_status is not None:
        import capo_ec2.types.route_server_bgp_status

        out["bgp_status"] = (
            capo_ec2.types.route_server_bgp_status._deserialize_ec2_query(
                child_bgp_status
            )
        )
    child_bfd_status = el.find("bfdStatus")
    if child_bfd_status is not None:
        import capo_ec2.types.route_server_bfd_status

        out["bfd_status"] = (
            capo_ec2.types.route_server_bfd_status._deserialize_ec2_query(
                child_bfd_status
            )
        )
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
