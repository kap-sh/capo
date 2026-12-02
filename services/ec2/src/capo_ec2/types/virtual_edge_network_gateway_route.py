"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRoute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boxed_integer
    import capo_ec2.types.string
    import capo_ec2.types.virtual_edge_network_gateway_route_preference
    import capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope_list
    import capo_ec2.types.virtual_edge_network_gateway_route_table_id
    import capo_ec2.types.virtual_edge_network_gateway_route_target_list
    import capo_ec2.types.virtual_edge_network_gateway_route_target_type


class VirtualEdgeNetworkGatewayRoute(TypedDict, closed=True):
    virtual_edge_network_gateway_route_table_id: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_table_id.VirtualEdgeNetworkGatewayRouteTableId"
    ]
    """<p>The ID of the virtual edge network gateway route table.</p>"""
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
    reachability_scopes: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope_list.VirtualEdgeNetworkGatewayRouteReachabilityScopeList"
    ]
    """<p>The reachability scopes of the route, which determine where the route is advertised.</p>"""
    route_preference: NotRequired[
        "capo_ec2.types.virtual_edge_network_gateway_route_preference.VirtualEdgeNetworkGatewayRoutePreference"
    ]
    """<p>The route preference. The gateway uses the most specific route that matches a destination. When routes for the same destination conflict, the route with the lowest route preference takes precedence. The default is 1 for static routes and 100 for routes learned from route server peers.</p>"""
    mtu: NotRequired["capo_ec2.types.boxed_integer.BoxedInteger"]
    """<p>The maximum transmission unit (MTU), in bytes, for the route. The MTU is 1500 for routes with the target type <code>internet</code>, and 8500 for other routes.</p>"""
    owner_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Amazon Web Services account that owns the route.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRoute, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "virtual_edge_network_gateway_route_table_id" in value:
        pairs.append(
            (
                f"{key_prefix}VirtualEdgeNetworkGatewayRouteTableId",
                str(value["virtual_edge_network_gateway_route_table_id"]),
            )
        )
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
    if "reachability_scopes" in value:
        import capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope_list

        capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope_list.serialize_ec2_query(
            value["reachability_scopes"], pairs, f"{key_prefix}ReachabilityScopeSet"
        )
    if "route_preference" in value:
        pairs.append((f"{key_prefix}RoutePreference", str(value["route_preference"])))
    if "mtu" in value:
        pairs.append((f"{key_prefix}Mtu", str(value["mtu"])))
    if "owner_id" in value:
        pairs.append((f"{key_prefix}OwnerId", str(value["owner_id"])))


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRoute:
    out: VirtualEdgeNetworkGatewayRoute = {}  # type: ignore[typeddict-item]
    child_virtual_edge_network_gateway_route_table_id = el.find(
        "virtualEdgeNetworkGatewayRouteTableId"
    )
    if child_virtual_edge_network_gateway_route_table_id is not None:
        out["virtual_edge_network_gateway_route_table_id"] = str(
            child_virtual_edge_network_gateway_route_table_id.text or ""
        )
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
    child_reachability_scopes = el.find("reachabilityScopeSet")
    if child_reachability_scopes is not None:
        import capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope_list

        out["reachability_scopes"] = (
            capo_ec2.types.virtual_edge_network_gateway_route_reachability_scope_list.deserialize_ec2_query(
                child_reachability_scopes
            )
        )
    child_route_preference = el.find("routePreference")
    if child_route_preference is not None:
        out["route_preference"] = int(child_route_preference.text or "")
    child_mtu = el.find("mtu")
    if child_mtu is not None:
        out["mtu"] = int(child_mtu.text or "")
    child_owner_id = el.find("ownerId")
    if child_owner_id is not None:
        out["owner_id"] = str(child_owner_id.text or "")
    return out
