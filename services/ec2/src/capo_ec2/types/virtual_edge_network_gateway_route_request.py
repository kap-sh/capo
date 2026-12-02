"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope_list
    import capo_ec2.types.virtual_edge_network_gateway_route_target_request_list
    import capo_ec2.types.virtual_edge_network_gateway_route_target_type


class VirtualEdgeNetworkGatewayRouteRequest(TypedDict, closed=True):
    ipv4_destination_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block used for the destination match. You must specify either <code>Ipv4DestinationCidrBlock</code> or <code>Ipv6DestinationCidrBlock</code>, but not both, and it must match the address family of the route table.</p>"""
    ipv6_destination_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR block used for the destination match. You must specify either <code>Ipv4DestinationCidrBlock</code> or <code>Ipv6DestinationCidrBlock</code>, but not both, and it must match the address family of the route table.</p>"""
    target_type: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_target_type.VirtualEdgeNetworkGatewayRouteTargetType"
    ]
    """<p>The type of target for the route, which determines where the gateway forwards matching traffic. Valid values:</p> <ul> <li> <p> <code>blackhole</code> – Drops matching traffic.</p> </li> <li> <p> <code>internet</code> – Forwards matching traffic to the internet.</p> </li> <li> <p> <code>subnet</code> – Forwards matching traffic to a secondary subnet.</p> </li> </ul>"""
    targets: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_target_request_list.VirtualEdgeNetworkGatewayRouteTargetRequestList"
    ]
    """<p>The targets of the route. For the target type <code>subnet</code>, you must specify at least one target. For the target types <code>blackhole</code> and <code>internet</code>, you can't specify targets.</p>"""
    reachability_scopes: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope_list.VirtualEdgeNetworkGatewayRouteReachabilityScopeList"
    ]
    """<p>The reachability scopes of the route, which determine where the route is advertised. You can specify reachability scopes only for routes with the target type <code>subnet</code>. If you don't specify a reachability scope, the route isn't advertised.</p>"""
    route_preference: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The route preference. The gateway uses the most specific route that matches a destination. When routes for the same destination conflict, the route with the lowest route preference takes precedence. Valid values are from 0 to 255. The default is 1.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteRequest,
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
        import capo_ec2.types.virtual_edge_network_gateway_route_target_request_list

        capo_ec2.types.virtual_edge_network_gateway_route_target_request_list.serialize_ec2_query(
            value["targets"], pairs, f"{key_prefix}Target"
        )
    if "reachability_scopes" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope_list

        capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope_list.serialize_ec2_query(
            value["reachability_scopes"], pairs, f"{key_prefix}ReachabilityScope"
        )
    if "route_preference" in value:
        pairs.append((f"{key_prefix}RoutePreference", str(value["route_preference"])))


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteRequest:
    out: VirtualEdgeNetworkGatewayRouteRequest = {}  # type: ignore[typeddict-item]
    child_ipv4_destination_cidr_block = el.find("Ipv4DestinationCidrBlock")
    if child_ipv4_destination_cidr_block is not None:
        out["ipv4_destination_cidr_block"] = str(
            child_ipv4_destination_cidr_block.text or ""
        )
    child_ipv6_destination_cidr_block = el.find("Ipv6DestinationCidrBlock")
    if child_ipv6_destination_cidr_block is not None:
        out["ipv6_destination_cidr_block"] = str(
            child_ipv6_destination_cidr_block.text or ""
        )
    child_target_type = el.find("TargetType")
    if child_target_type is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_target_type

        out["target_type"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_target_type.deserialize_ec2_query(
                child_target_type
            )
        )
    child_targets = el.find("Target")
    if child_targets is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_target_request_list

        out["targets"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_target_request_list.deserialize_ec2_query(
                child_targets
            )
        )
    child_reachability_scopes = el.find("ReachabilityScope")
    if child_reachability_scopes is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope_list

        out["reachability_scopes"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope_list.deserialize_ec2_query(
                child_reachability_scopes
            )
        )
    child_route_preference = el.find("RoutePreference")
    if child_route_preference is not None:
        out["route_preference"] = int(child_route_preference.text or "")
    return out
