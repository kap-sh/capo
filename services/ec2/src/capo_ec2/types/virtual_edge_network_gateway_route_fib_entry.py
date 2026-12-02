"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteFibEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_route_target_list
    import capo_ec2.types.virtual_edge_network_gateway_route_target_type


class VirtualEdgeNetworkGatewayRouteFibEntry(TypedDict, closed=True):
    ipv4_destination_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block used for the destination match.</p>"""
    ipv6_destination_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR block used for the destination match.</p>"""
    target_type: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_target_type.VirtualEdgeNetworkGatewayRouteTargetType"
    ]
    """<p>The type of target for the route, which determines where the gateway forwards matching traffic. Valid values:</p> <ul> <li> <p> <code>blackhole</code> – Drops matching traffic.</p> </li> <li> <p> <code>internet</code> – Forwards matching traffic to the internet.</p> </li> <li> <p> <code>subnet</code> – Forwards matching traffic to a secondary subnet.</p> </li> </ul>"""
    targets: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_target_list.VirtualEdgeNetworkGatewayRouteTargetList"
    ]
    """<p>The targets that the route forwards traffic to. A target is one of the following:</p> <ul> <li> <p>A blackhole, which drops the traffic.</p> </li> <li> <p>An IP address.</p> </li> <li> <p>A secondary subnet.</p> </li> <li> <p>The internet.</p> </li> </ul>"""
    mtu: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The maximum transmission unit (MTU), in bytes, for the route.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteFibEntry,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "ipv4_destination_cidr_block" in value:
        pairs.append(
            (
                f"{key_prefix}Ipv4DestinationCidrBlock",
                str(value["ipv4_destination_cidr_block"]),
            )
        )
    if "ipv6_destination_cidr_block" in value:
        pairs.append(
            (
                f"{key_prefix}Ipv6DestinationCidrBlock",
                str(value["ipv6_destination_cidr_block"]),
            )
        )
    if "target_type" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_target_type

        capo_ec2.types.virtual_edge_network_gateway_route_target_type.serialize_ec2_query(
            value["target_type"], pairs, f"{key_prefix}TargetType"
        )
    if "targets" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_target_list

        capo_ec2.types.virtual_edge_network_gateway_route_target_list.serialize_ec2_query(
            value["targets"], pairs, f"{key_prefix}TargetSet"
        )
    if "mtu" in value:
        pairs.append((f"{key_prefix}Mtu", str(value["mtu"])))


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteFibEntry:
    out: VirtualEdgeNetworkGatewayRouteFibEntry = {}  # type: ignore[typeddict-item]
    child_ipv4_destination_cidr_block = el.find("ipv4DestinationCidrBlock")
    if child_ipv4_destination_cidr_block is not None:
        out["ipv4_destination_cidr_block"] = str(
            child_ipv4_destination_cidr_block.text or ""
        )
    child_ipv6_destination_cidr_block = el.find("ipv6DestinationCidrBlock")
    if child_ipv6_destination_cidr_block is not None:
        out["ipv6_destination_cidr_block"] = str(
            child_ipv6_destination_cidr_block.text or ""
        )
    child_target_type = el.find("targetType")
    if child_target_type is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_target_type

        out["target_type"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_target_type.deserialize_ec2_query(
                child_target_type
            )
        )
    child_targets = el.find("targetSet")
    if child_targets is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_target_list

        out["targets"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_target_list.deserialize_ec2_query(
                child_targets
            )
        )
    child_mtu = el.find("mtu")
    if child_mtu is not None:
        out["mtu"] = int(child_mtu.text or "")
    return out
