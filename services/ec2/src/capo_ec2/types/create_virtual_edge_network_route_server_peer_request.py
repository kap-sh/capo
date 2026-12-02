"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVirtualEdgeNetworkRouteServerPeerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.long
    import capo_ec2.types.secondary_subnet_id
    import capo_ec2.types.string
    import capo_ec2.types.tag_specification_list
    import capo_ec2.types.virtual_edge_network_route_server_peer_bgp_options_request
    import capo_ec2.types.virtual_edge_network_route_server_peer_endpoint


class CreateVirtualEdgeNetworkRouteServerPeerRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see <a href="https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html">Ensure Idempotency</a>.</p>"""
    amazon_side_asn: NotRequired["capo_ec2.types.long.Long"]
    """<p>The autonomous system number (ASN) for the Amazon side of the BGP session. The ASN must be a private ASN in the range 64512-65534 or 4200000000-4294967294.</p>"""
    bgp_options: NotRequired[
        "capo_ec2.types.virtual_edge_network_route_server_peer_bgp_options_request.VirtualEdgeNetworkRouteServerPeerBgpOptionsRequest"
    ]
    """<p>The BGP options for the route server peer.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    ipv4_peer_address_range: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block of the instance IP addresses that are authorized to establish BGP sessions with the route server endpoint. Specify <code>Ipv4PeerAddressRange</code> for an IPv4 secondary subnet or <code>Ipv6PeerAddressRange</code> for an IPv6 secondary subnet, but not both. The range must be within the CIDR block of the secondary subnet and must not include the subnet's reserved IP addresses. It must not overlap the peer address range of another route server peer on the same route server endpoint. Route server peers on different endpoints can use the same range, which is the expected configuration for a redundant pair.</p>"""
    ipv6_peer_address_range: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR block of the instance IP addresses that are authorized to establish BGP sessions with the route server endpoint. Specify <code>Ipv4PeerAddressRange</code> for an IPv4 secondary subnet or <code>Ipv6PeerAddressRange</code> for an IPv6 secondary subnet, but not both. The range must be within the CIDR block of the secondary subnet and must not include the subnet's reserved IP addresses. It must not overlap the peer address range of another route server peer on the same route server endpoint. Route server peers on different endpoints can use the same range, which is the expected configuration for a redundant pair.</p>"""
    secondary_subnet_id: NotRequired[
        "capo_ec2.types.secondary_subnet_id.SecondarySubnetId"
    ]
    """<p>The ID of the secondary subnet in which to create the route server peer.</p>"""
    tag_specifications: NotRequired[
        "capo_ec2.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>The tags to assign to the route server peer.</p>"""
    route_server_endpoint: NotRequired[
        "capo_ec2.types.virtual_edge_network_route_server_peer_endpoint.VirtualEdgeNetworkRouteServerPeerEndpoint"
    ]
    """<p>The route server endpoint in the secondary subnet to peer with. Each route server peer connects to one endpoint, and each endpoint is an independent BGP speaker.</p> <p>For redundancy, create a route server peer for each endpoint, with the same peer address range, ASNs, and BGP options. If you create a peer for only one endpoint, BGP sessions to the other endpoint don't come up and you have no route server redundancy.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: CreateVirtualEdgeNetworkRouteServerPeerRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "amazon_side_asn" in value:
        pairs.append((f"{key_prefix}AmazonSideAsn", str(value["amazon_side_asn"])))
    if "bgp_options" in value:
        import capo_ec2.types.virtual_edge_network_route_server_peer_bgp_options_request

        capo_ec2.types.virtual_edge_network_route_server_peer_bgp_options_request.serialize_ec2_query(
            value["bgp_options"], pairs, f"{key_prefix}BgpOptions"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "ipv4_peer_address_range" in value:
        pairs.append(
            (f"{key_prefix}Ipv4PeerAddressRange", str(value["ipv4_peer_address_range"]))
        )
    if "ipv6_peer_address_range" in value:
        pairs.append(
            (f"{key_prefix}Ipv6PeerAddressRange", str(value["ipv6_peer_address_range"]))
        )
    if "secondary_subnet_id" in value:
        pairs.append(
            (f"{key_prefix}SecondarySubnetId", str(value["secondary_subnet_id"]))
        )
    if "tag_specifications" in value:
        import capo_ec2.types.tag_specification_list

        capo_ec2.types.tag_specification_list.serialize_ec2_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecification"
        )
    if "route_server_endpoint" in value:
        import capo_ec2.types.virtual_edge_network_route_server_peer_endpoint

        capo_ec2.types.virtual_edge_network_route_server_peer_endpoint.serialize_ec2_query(
            value["route_server_endpoint"], pairs, f"{key_prefix}RouteServerEndpoint"
        )


def deserialize_ec2_query(
    el: Element,
) -> CreateVirtualEdgeNetworkRouteServerPeerRequest:
    out: CreateVirtualEdgeNetworkRouteServerPeerRequest = {}  # type: ignore[typeddict-item]
    child_client_token = el.find("ClientToken")
    if child_client_token is not None:
        out["client_token"] = str(child_client_token.text or "")
    child_amazon_side_asn = el.find("AmazonSideAsn")
    if child_amazon_side_asn is not None:
        out["amazon_side_asn"] = int(child_amazon_side_asn.text or "")
    child_bgp_options = el.find("BgpOptions")
    if child_bgp_options is not None:
        import capo_ec2.types.virtual_edge_network_route_server_peer_bgp_options_request

        out["bgp_options"] = (
            capo_ec2.types.virtual_edge_network_route_server_peer_bgp_options_request.deserialize_ec2_query(
                child_bgp_options
            )
        )
    child_dry_run = el.find("DryRun")
    if child_dry_run is not None:
        out["dry_run"] = (child_dry_run.text or "").lower() == "true"
    child_ipv4_peer_address_range = el.find("Ipv4PeerAddressRange")
    if child_ipv4_peer_address_range is not None:
        out["ipv4_peer_address_range"] = str(child_ipv4_peer_address_range.text or "")
    child_ipv6_peer_address_range = el.find("Ipv6PeerAddressRange")
    if child_ipv6_peer_address_range is not None:
        out["ipv6_peer_address_range"] = str(child_ipv6_peer_address_range.text or "")
    child_secondary_subnet_id = el.find("SecondarySubnetId")
    if child_secondary_subnet_id is not None:
        out["secondary_subnet_id"] = str(child_secondary_subnet_id.text or "")
    child_tag_specifications = el.find("TagSpecification")
    if child_tag_specifications is not None:
        import capo_ec2.types.tag_specification_list

        out["tag_specifications"] = (
            capo_ec2.types.tag_specification_list.deserialize_ec2_query(
                child_tag_specifications
            )
        )
    child_route_server_endpoint = el.find("RouteServerEndpoint")
    if child_route_server_endpoint is not None:
        import capo_ec2.types.virtual_edge_network_route_server_peer_endpoint

        out["route_server_endpoint"] = (
            capo_ec2.types.virtual_edge_network_route_server_peer_endpoint.deserialize_ec2_query(
                child_route_server_endpoint
            )
        )
    return out
