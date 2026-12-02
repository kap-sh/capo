"""Generated from Smithy shape ``com.amazonaws.ec2#Route``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.carrier_gateway_id
    import capo_ec2.types.core_network_arn
    import capo_ec2.types.igw_firewall
    import capo_ec2.types.odb_network_arn
    import capo_ec2.types.route_origin
    import capo_ec2.types.route_state
    import capo_ec2.types.string


class Route(TypedDict, closed=True):
    destination_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block used for the destination match.</p>"""
    destination_ipv6_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR block used for the destination match.</p>"""
    destination_prefix_list_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The prefix of the Amazon Web Services service.</p>"""
    egress_only_internet_gateway_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the egress-only internet gateway.</p>"""
    gateway_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of a gateway attached to your VPC.</p>"""
    instance_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of a NAT instance in your VPC.</p>"""
    instance_owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of Amazon Web Services account that owns the instance.</p>"""
    nat_gateway_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of a NAT gateway.</p>"""
    transit_gateway_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of a transit gateway.</p>"""
    local_gateway_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the local gateway.</p>"""
    carrier_gateway_id: NotRequired[
        "capo_ec2.types.carrier_gateway_id.CarrierGatewayId"
    ]
    """<p>The ID of the carrier gateway.</p>"""
    network_interface_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the network interface.</p>"""
    origin: NotRequired["capo_ec2.types.route_origin.RouteOrigin"]
    """<p>Describes how the route was created.</p> <ul> <li> <p> <code>CreateRouteTable</code> - The route was automatically created when the route table was created.</p> </li> <li> <p> <code>CreateRoute</code> - The route was manually added to the route table.</p> </li> <li> <p> <code>EnableVgwRoutePropagation</code> - The route was propagated by route propagation.</p> </li> <li> <p> <code>Advertisement</code> - The route was created dynamically by Amazon VPC Route Server.</p> </li> </ul>"""
    state: NotRequired["capo_ec2.types.route_state.RouteState"]
    """<p>The state of the route. The <code>blackhole</code> state indicates that the route's target isn't available (for example, the specified gateway isn't attached to the VPC, or the specified NAT instance has been terminated).</p>"""
    vpc_peering_connection_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of a VPC peering connection.</p>"""
    core_network_arn: NotRequired["capo_ec2.types.core_network_arn.CoreNetworkArn"]
    """<p>The Amazon Resource Name (ARN) of the core network.</p>"""
    odb_network_arn: NotRequired["capo_ec2.types.odb_network_arn.OdbNetworkArn"]
    """<p>The Amazon Resource Name (ARN) of the ODB network.</p>"""
    ip_address: NotRequired["capo_ec2.types.string.String"]
    """<p>The next hop IP address for routes propagated by VPC Route Server into VPC route tables.</p>"""
    igw_firewall: NotRequired["capo_ec2.types.igw_firewall.IgwFirewall"]
    """<p>Information about the Automated Internet Firewall that inspects traffic for this route. The response includes this value only for routes that target an internet gateway or egress-only internet gateway in a VPC that has a firewall. The route target remains the internet gateway or egress-only internet gateway.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: Route, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "destination_cidr_block" in value:
        pairs.append(
            (f"{key_prefix}DestinationCidrBlock", str(value["destination_cidr_block"]))
        )
    if "destination_ipv6_cidr_block" in value:
        pairs.append(
            (
                f"{key_prefix}DestinationIpv6CidrBlock",
                str(value["destination_ipv6_cidr_block"]),
            )
        )
    if "destination_prefix_list_id" in value:
        pairs.append(
            (
                f"{key_prefix}DestinationPrefixListId",
                str(value["destination_prefix_list_id"]),
            )
        )
    if "egress_only_internet_gateway_id" in value:
        pairs.append(
            (
                f"{key_prefix}EgressOnlyInternetGatewayId",
                str(value["egress_only_internet_gateway_id"]),
            )
        )
    if "gateway_id" in value:
        pairs.append((f"{key_prefix}GatewayId", str(value["gateway_id"])))
    if "instance_id" in value:
        pairs.append((f"{key_prefix}InstanceId", str(value["instance_id"])))
    if "instance_owner_id" in value:
        pairs.append((f"{key_prefix}InstanceOwnerId", str(value["instance_owner_id"])))
    if "nat_gateway_id" in value:
        pairs.append((f"{key_prefix}NatGatewayId", str(value["nat_gateway_id"])))
    if "transit_gateway_id" in value:
        pairs.append(
            (f"{key_prefix}TransitGatewayId", str(value["transit_gateway_id"]))
        )
    if "local_gateway_id" in value:
        pairs.append((f"{key_prefix}LocalGatewayId", str(value["local_gateway_id"])))
    if "carrier_gateway_id" in value:
        pairs.append(
            (f"{key_prefix}CarrierGatewayId", str(value["carrier_gateway_id"]))
        )
    if "network_interface_id" in value:
        pairs.append(
            (f"{key_prefix}NetworkInterfaceId", str(value["network_interface_id"]))
        )
    if "origin" in value:
        import capo_ec2.types.route_origin

        capo_ec2.types.route_origin.serialize_ec2_query(
            value["origin"], pairs, f"{key_prefix}Origin"
        )
    if "state" in value:
        import capo_ec2.types.route_state

        capo_ec2.types.route_state.serialize_ec2_query(
            value["state"], pairs, f"{key_prefix}State"
        )
    if "vpc_peering_connection_id" in value:
        pairs.append(
            (
                f"{key_prefix}VpcPeeringConnectionId",
                str(value["vpc_peering_connection_id"]),
            )
        )
    if "core_network_arn" in value:
        pairs.append((f"{key_prefix}CoreNetworkArn", str(value["core_network_arn"])))
    if "odb_network_arn" in value:
        pairs.append((f"{key_prefix}OdbNetworkArn", str(value["odb_network_arn"])))
    if "ip_address" in value:
        pairs.append((f"{key_prefix}IpAddress", str(value["ip_address"])))
    if "igw_firewall" in value:
        import capo_ec2.types.igw_firewall

        capo_ec2.types.igw_firewall.serialize_ec2_query(
            value["igw_firewall"], pairs, f"{key_prefix}IgwFirewall"
        )


def deserialize_ec2_query(el: Element) -> Route:
    out: Route = {}  # type: ignore[typeddict-item]
    child_destination_cidr_block = el.find("destinationCidrBlock")
    if child_destination_cidr_block is not None:
        out["destination_cidr_block"] = str(child_destination_cidr_block.text or "")
    child_destination_ipv6_cidr_block = el.find("destinationIpv6CidrBlock")
    if child_destination_ipv6_cidr_block is not None:
        out["destination_ipv6_cidr_block"] = str(
            child_destination_ipv6_cidr_block.text or ""
        )
    child_destination_prefix_list_id = el.find("destinationPrefixListId")
    if child_destination_prefix_list_id is not None:
        out["destination_prefix_list_id"] = str(
            child_destination_prefix_list_id.text or ""
        )
    child_egress_only_internet_gateway_id = el.find("egressOnlyInternetGatewayId")
    if child_egress_only_internet_gateway_id is not None:
        out["egress_only_internet_gateway_id"] = str(
            child_egress_only_internet_gateway_id.text or ""
        )
    child_gateway_id = el.find("gatewayId")
    if child_gateway_id is not None:
        out["gateway_id"] = str(child_gateway_id.text or "")
    child_instance_id = el.find("instanceId")
    if child_instance_id is not None:
        out["instance_id"] = str(child_instance_id.text or "")
    child_instance_owner_id = el.find("instanceOwnerId")
    if child_instance_owner_id is not None:
        out["instance_owner_id"] = str(child_instance_owner_id.text or "")
    child_nat_gateway_id = el.find("natGatewayId")
    if child_nat_gateway_id is not None:
        out["nat_gateway_id"] = str(child_nat_gateway_id.text or "")
    child_transit_gateway_id = el.find("transitGatewayId")
    if child_transit_gateway_id is not None:
        out["transit_gateway_id"] = str(child_transit_gateway_id.text or "")
    child_local_gateway_id = el.find("localGatewayId")
    if child_local_gateway_id is not None:
        out["local_gateway_id"] = str(child_local_gateway_id.text or "")
    child_carrier_gateway_id = el.find("carrierGatewayId")
    if child_carrier_gateway_id is not None:
        out["carrier_gateway_id"] = str(child_carrier_gateway_id.text or "")
    child_network_interface_id = el.find("networkInterfaceId")
    if child_network_interface_id is not None:
        out["network_interface_id"] = str(child_network_interface_id.text or "")
    child_origin = el.find("origin")
    if child_origin is not None:
        import capo_ec2.types.route_origin

        out["origin"] = capo_ec2.types.route_origin.deserialize_ec2_query(child_origin)
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.route_state

        out["state"] = capo_ec2.types.route_state.deserialize_ec2_query(child_state)
    child_vpc_peering_connection_id = el.find("vpcPeeringConnectionId")
    if child_vpc_peering_connection_id is not None:
        out["vpc_peering_connection_id"] = str(
            child_vpc_peering_connection_id.text or ""
        )
    child_core_network_arn = el.find("coreNetworkArn")
    if child_core_network_arn is not None:
        out["core_network_arn"] = str(child_core_network_arn.text or "")
    child_odb_network_arn = el.find("odbNetworkArn")
    if child_odb_network_arn is not None:
        out["odb_network_arn"] = str(child_odb_network_arn.text or "")
    child_ip_address = el.find("ipAddress")
    if child_ip_address is not None:
        out["ip_address"] = str(child_ip_address.text or "")
    child_igw_firewall = el.find("igwFirewall")
    if child_igw_firewall is not None:
        import capo_ec2.types.igw_firewall

        out["igw_firewall"] = capo_ec2.types.igw_firewall.deserialize_ec2_query(
            child_igw_firewall
        )
    return out
